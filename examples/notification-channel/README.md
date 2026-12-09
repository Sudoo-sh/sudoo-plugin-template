# Webhook alerts

Posts the alerts of your [Sudoo.sh](https://sudoo.sh) panel to a chat channel through an incoming webhook: Slack,
Mattermost, Rocket.Chat (Slack format) or Discord.

> This is the second example of the Sudoo.sh plugin template: a plugin with Python code behind an entry point,
> settings and a permission. It is a starting point, not a product. The notification group (`sudoo.notifications`)
> is planned for Sudoo.sh 2.0, so its interface may still change.

## Settings

| Setting | Default | Meaning |
| :--- | :--- | :--- |
| Webhook address | (empty) | The incoming-webhook address from your chat (https only). Empty: nothing is sent. Kept as a secret. |
| Send alerts from | `warning` | `info`, `success`, `warning` or `error`: alerts below this level are not sent. |
| Message format | `slack` | `slack` sends `{"text": ...}`; `discord` sends `{"content": ...}`. |

## What it sends

One message per alert, for example:

```
Error: Update of sales-main failed
git pull: merge conflict in addons/sale/models.py
https://panel.example.test/instances/sales-main
```

## Install and set up

1. Install the plugin. It needs Sudoo.sh 2.0.0 or newer (`min_sudoo_version` in `manifest.json`).
2. Create an incoming webhook in your chat and copy its address. It must start with `https://`.
3. Open the plugin's settings. Paste the address into **Webhook address**, and choose **Send alerts from** and
   **Message format**.
4. Save. A bad value (an address that is not https, an unknown
   level or format) is refused at start with a sentence that names the setting.

If the chat refuses a message, the plugin raises an error that says so with the HTTP status (for example
`The webhook refused the alert (HTTP 404). Check the webhook address.`), and the panel retries.

## Permissions

`network.outbound`: it connects to the webhook address you set, and nowhere else. Redirects are not followed.

## Licence

MIT, see LICENSE.md.
