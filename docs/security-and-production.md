# Security And Production Guidance

## Token Hygiene

Never commit Recraft API tokens to git.

The original prototype repo contained a hardcoded token in source code. That is exactly the class of issue a public resource repo should eliminate. Use:

- `.env`
- secrets managers
- deployment platform secret stores

## Treat Asset URLs Carefully

The current official Appendix states that generated images are:

- stored for approximately 24 hours
- directly accessible via signed URLs without authentication

That means:

- you should not assume links are permanent
- you should not treat returned URLs as private storage
- you may want to download, proxy, or re-store outputs in your own storage layer

## Rate Limits

The current Appendix documents:

- 100 images per minute per user
- 5 requests per second

Design recommendations:

- queue bursty jobs
- retry with jitter on transient failures
- cap user-side concurrency
- log request IDs and payload metadata

## Multipart Validation Checklist

Before calling upload-based endpoints:

- confirm file size
- confirm file format
- confirm image dimensions
- confirm mask dimensions match source image when required
- confirm masks are truly black and white where required

## Observability Checklist

Log at least:

- endpoint name
- model
- size
- number of outputs
- latency
- status code
- request correlation ID in your own system

Avoid logging:

- bearer tokens
- raw user prompts if your product has privacy commitments that prohibit it

## Production Architecture Recommendation

For serious applications, do not let browsers call Recraft directly. Prefer:

1. browser or client app
2. your backend or edge function
3. Recraft API
4. your own persistence and delivery layer

This keeps credentials server-side and gives you a place to enforce policy, moderation, billing attribution, and retries.
