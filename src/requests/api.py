#    Copyright 2012-2013 Kenneth Reitz

#    Licensed under the Apache License, Version 2.0 (the "License");
#    you may not use this file except in compliance with the License.
#    You may obtain a copy of the License at

#       http://www.apache.org/licenses/LICENSE-2.0

#    Unless required by applicable law or agreed to in writing, software
#    distributed under the License is distributed on an "AS IS" BASIS,
#    WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
#    See the License for the specific language governing permissions and
#    limitations under the License.

"""
requests.api
~~~~~~~~~~~~~

This module implements the requests API.

:copyright: 2012-2013 Kenneth Reitz
:license: Apache2, see LICENSE for more details.
"""

from . import adapters
from .auth import auth as _auth
from .models import Request, Response, PreparedRequest
from .sessions import Session, session
from .status_codes import codes
from .structures import CaseInsensitiveDict


def request(method, url, params=None, data=None, headers=None, cookies=None, files=None, auth=None, timeout=None, allow_redirects=True, proxies=None, hooks=None, stream=None, verify=None, cert=None, json=None):
    """Constructs and sends a :class:`Request <Request>`.
    Returns :class:`Response <Response>` object.

    :param method: HTTP method.
    :param url: URL string.
    :param params: (optional) Dictionary of querystring data to attach to the
        URL.
    :param data: (optional) Dictionary of HTTP data to attach to the
        body of the request. MultipartEncoder for streaming uploads.
    :param json: (optional) JSON data to attach to the body of the request.
    :param headers: (optional) Dictionary of HTTP Headers to attach to the
        request.
    :param cookies: (optional) Dict or CookieJar object to attach to the
        request.
    :param files: (optional) Dictionary of ``'filename': file-like-objects``
        for multipart encoding upload.
    :param auth: (optional) AuthObject to enable Basic/Digest/Custom HTTP Auth.
    :param timeout: (optional) Float describing the timeout of the
        request. (Use ``socket.setdefaulttimeout()`` as fallback)
    :param allow_redirects: (optional) Boolean. Set to True if POST/PUT/DELETE
        redirect following is allowed.
    :param proxies: (optional) Dictionary mapping protocol to the URL of
        the proxy.
    :param stream: (optional) Boolean indicating if the response content
        should be immediately downloaded (False) or streamed
        (True).
    :param verify: (optional) if ``True``, the SSL cert will be verified.
        If a string path to a CA bundle, the cert will be verified against
        that.
    :param cert: (optional) if a string path to SSL client cert file (.pem)
        or a tuple of (cert file, key file).
    :param hooks: (optional) Dictionary mapping hook names to callback
        functions.

    Usage::

      >>> import requests
      >>> req = requests.request('GET', 'http://httpbin.org/get')
      <Response [200]>
    """

    # Create the Request
    session = Session()
    prep = session.prepare_request(
        Request(
            method=method,
            url=url,
            headers=headers,
            files=files,
            data=data or {},
            json=json,
            params=params or {},
            auth=auth,
            cookies=cookies,
            hooks=hooks,
        )
    )
    settings = session.merge_environment_settings(
        prep,
        proxies or {},
        stream,
        verify,
        cert
    )
    # Send the request
    send_kwargs = {
        'timeout': timeout,
        'allow_redirects': allow_redirects,
    }
    send_kwargs.update(settings)
    resp = session.send(prep, **send_kwargs)

    return resp


def get(url, params=None, **kwargs):
    """Sends a GET request. Returns :class:`Response` object.

    :param url: URL for the new :class:`Request` object.
    :param params: (optional) Dictionary of querystring data to attach to the
        URL.
    :param kwargs: Optional arguments that ``request`` takes.
    """

    kwargs.setdefault('allow_redirects', True)
    return request('GET', url, params=params, **kwargs)


def options(url, **kwargs):
    """Sends a OPTIONS request. Returns :class:`Response` object.

    :param url: URL for the new :class:`Request` object.
    :param kwargs: Optional arguments that ``request`` takes.
    """

    kwargs.setdefault('allow_redirects', True)
    return request('OPTIONS', url, **kwargs)


def head(url, **kwargs):
    """Sends a HEAD request. Returns :class:`Response` object.

    :param url: URL for the new :class:`Request` object.
    :param kwargs: Optional arguments that ``request`` takes.
    """

    kwargs.setdefault('allow_redirects', False)
    return request('HEAD', url, **kwargs)


def post(url, data=None, json=None, **kwargs):
    """Sends a POST request. Returns :class:`Response` object.

    :param url: URL for the new :class:`Request` object.
    :param data: (optional) Dictionary of HTTP data to attach to the
        body of the request.
    :param json: (optional) JSON data to attach to the body of the request.
    :param kwargs: Optional arguments that ``request`` takes.
    """

    return request('POST', url, data=data, json=json, **kwargs)


def put(url, data=None, **kwargs):
    """Sends a PUT request. Returns :class:`Response` object.

    :param url: URL for the new :class:`Request` object.
    :param data: (optional) Dictionary of HTTP data to attach to the
        body of the request.
    :param kwargs: Optional arguments that ``request`` takes.
    """

    return request('PUT', url, data=data, **kwargs)


def patch(url, data=None, **kwargs):
    """Sends a PATCH request. Returns :class:`Response` object.

    :param url: URL for the new :class:`Request` object.
    :param data: (optional) Dictionary of HTTP data to attach to the
        body of the request.
    :param kwargs: Optional arguments that ``request`` takes.
    """

    return request('PATCH', url, data=data, **kwargs)


def delete(url, **kwargs):
    """Sends a DELETE request. Returns :class:`Response` object.

    :param url: URL for the new :class:`Request` object.
    :param kwargs: Optional arguments that ``request`` takes.
    """

    return request('DELETE', url, **kwargs)
