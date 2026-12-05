#
#  GoogleFindMyTools - A set of tools to interact with the Google Find My API
#  Copyright © 2024 Leon Böttger. All rights reserved.
#

import gpsoauth

# android.clients.google.com has no IPv6 address. This name serves the same /auth call.
gpsoauth.AUTH_URL = "https://android.googleapis.com/auth"

from Auth.aas_token_retrieval import get_aas_token
from Auth.auth_response import require_response_field
from Auth.fcm_receiver import FcmReceiver


def request_token(username, scope, play_services = False):

    aas_token = get_aas_token()
    android_id = FcmReceiver().get_android_id()
    request_app = 'com.google.android.gms' if play_services else 'com.google.android.apps.adm'

    auth_response = gpsoauth.perform_oauth(
        username, aas_token, android_id,
        service='oauth2:https://www.googleapis.com/auth/' + scope,
        app=request_app,
        client_sig='38918a453d07199354f8b19af05ec6562ced5788')
    token = require_response_field(
        auth_response,
        'Auth',
        f"OAuth token request for scope '{scope}'"
    )

    return token
