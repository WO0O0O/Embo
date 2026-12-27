# Security classes

Source-code checks. For each, find the untrusted input, the dangerous use, and the line that should stand between them.

## Any app
- **Access control.** Every read and write checks that this user owns this record, on the server. Try swapped ids, a lower role, and calling the action directly instead of through the page.
- **Sign-in and sessions.** Reset and invite tokens are random, single use and expire. Sessions rotate at login and end at logout. Messages do not reveal who has an account.
- **Injection.** Untrusted text in SQL, shell commands, templates, file paths, regexes or HTML. Check command arguments that start with `-`.
- **Files and archives.** `..` and absolute paths, symlinks, decompression bombs, type checked by content.
- **Server-side requests.** A user-supplied URL fetched by the server. Check redirects, private addresses and DNS changing between the check and the use.
- **Deserialising and parsing.** Unsafe YAML or pickle, prototype pollution, regexes that hang.
- **Races.** Check then act on balances, coupons, invites and limits. Send the request many times at once.
- **Secrets.** In code, git history, logs, error pages, client bundles. Scan with `gitleaks --redact` if it is installed, so values are not printed.
- **Crypto.** Hand-made schemes, non-constant-time compares, predictable randomness, passwords without a slow hash.

## Web and SaaS
- **Next.js.** Server actions are public endpoints, so each needs its own check. Middleware alone is not access control. Look for secrets in `NEXT_PUBLIC_`, private data passed to client components, and cached pages holding one user's data.
- **Supabase and Postgres.** RLS on every exposed table, with a policy for each operation and `WITH CHECK` on writes. `SECURITY DEFINER` functions fix `search_path`, check `auth.uid()` and revoke from `public` and `anon`. No service-role key near the browser. Check views, storage buckets and realtime.
- **Payments.** Prices come from the server. Webhooks verify the signature on the raw body, reject old timestamps and handle repeats. Access is granted by the webhook, not the success page.
- **Webhooks and OAuth.** `state` and PKCE, exact redirect match, tokens stored encrypted, least scope.
- **Browser.** Stored and DOM XSS, CSRF on cookie-based writes, open redirects, `postMessage` origin, CORS that reflects any origin with credentials.
- **Limits.** Sign-in, reset, AI and email routes have a limit that holds across serverless instances.

## AI features
- **Prompt injection.** Text from users, mail, web pages or files reaches a model that holds tools or private data. Ask what the worst tool call would do, and whether a person approves it.
- **Model output is untrusted.** Checked before it becomes HTML, SQL, a command, a URL or a recipient.
- **Leaks and cost.** One user's data in another's context, secrets in system prompts, no spending cap per user.
- **Agent tools and MCP.** Tools check the caller, take narrow input and cannot send, pay or delete unapproved.

## Supply chain and CI
- **GitHub Actions.** `pull_request_target` that checks out the PR's code, `${{ github.event... }}` inside `run:`, broad token permissions, third-party actions not pinned to a commit.
- **Dependencies.** Known advisories on a path that is used, no lockfile, install scripts, internal package names free to register.
- **Installers and updaters.** Content fetched without integrity checks, or written outside the target folder.

## Fix the class
After each finding, search for the same pattern everywhere. Prefer a fix at the shared choke point over one patch per route, and add a test that would catch the next one.
