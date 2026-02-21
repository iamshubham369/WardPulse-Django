/**
 * Zenith Auth Wrapper
 * Handles transparent JWT refresh and authenticated requests.
 */

async function zenithFetch(url, options = {}) {
    let accessToken = localStorage.getItem('token');

    // Initialize headers effectively
    const headers = new Headers(options.headers || {});
    if (accessToken && !headers.has('Authorization')) {
        headers.set('Authorization', `Bearer ${accessToken}`);
    }

    // Support JSON by default if body is a plain object
    if (options.body && typeof options.body === 'object' && !(options.body instanceof FormData)) {
        if (!headers.has('Content-Type')) {
            headers.set('Content-Type', 'application/json');
        }
        options.body = JSON.stringify(options.body);
    }

    options.headers = headers;
    let response = await fetch(url, options);

    if (response.status === 401) {
        const refreshToken = localStorage.getItem('refresh_token');
        if (refreshToken && refreshToken !== 'undefined' && refreshToken !== 'null') {
            console.log('[Zenith Auth] Access token expired. Attempting refresh...');

            try {
                const refreshRes = await fetch('/api/auth/token/refresh/', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ refresh: refreshToken })
                });

                if (refreshRes.ok) {
                    const data = await refreshRes.json();
                    localStorage.setItem('token', data.access);

                    // Retry original request with new token
                    headers.set('Authorization', `Bearer ${data.access}`);
                    options.headers = headers;

                    console.log('[Zenith Auth] Refresh successful. Retrying original request.');
                    return await fetch(url, options);
                } else {
                    console.error('[Zenith Auth] Refresh token invalid or expired. Redirecting to login.');
                    localStorage.removeItem('token');
                    localStorage.removeItem('refresh_token');
                    window.location.href = '/login/?expired=true';
                }
            } catch (err) {
                console.error('[Zenith Auth] Critical failure during token refresh:', err);
            }
        } else {
            console.warn('[Zenith Auth] No valid refresh token found. Redirecting to login.');
            window.location.href = '/login/?session=none';
        }
    }

    return response;
}

// Global export
window.zenithFetch = zenithFetch;
