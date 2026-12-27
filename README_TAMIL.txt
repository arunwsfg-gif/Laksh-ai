LAKSH AI — V7 AI Provider Integration Starter
================================================

WHAT IS CONNECTED
- Server-side fal.ai client integration.
- Secure API key is read from server environment variable FAL_KEY.
- AI Image Generation queue is preconfigured to fal-ai/flux/schnell.
- Queue job submission and status/result polling endpoints.
- Media upload endpoint sends selected image/video/audio files to fal CDN.
- Additional tool slots exist for Video, Editing, Upscale, Music, Talking Photo,
  Face Swap, Background Change and Dress Change. Each requires a compatible
  model ID and model-specific input schema to be configured.

IMPORTANT LIMITATIONS
- This is an integration starter, not a finished production platform.
- Only image generation has a starter model ID. Other model slots are blank.
- Different AI models require different input fields. Configure the correct model
  ID and adapt the UI payload to that model's published API schema before use.
- The app does not yet include login, database, persistent job history, payment
  verification, credit accounting, abuse controls, or production-grade storage
  deletion workflows.
- fal CDN uploads are public by default. Do not upload sensitive media. Configure
  media retention/deletion and user consent before production.
- Face swap and appearance-edit features must only be used with the subject's
  permission. Clearly disclose synthetic/AI-edited outputs.
- Never put API keys in browser JavaScript or commit the .env file.

SETUP (Windows / Replit / hosting)
1. Install Node.js 18 or newer.
2. Extract this ZIP.
3. Open a terminal in the laksh_ai_professional_v7 folder.
4. Run: npm install
5. Copy .env.example to .env
6. Create a fal.ai account and create an API key:
   https://fal.ai/dashboard/keys
7. Put the key after FAL_KEY= in .env. Do not share the key in ChatGPT.
8. Run: npm start
9. Open: http://localhost:3000
10. Check: http://localhost:3000/api/health

SERVER ENVIRONMENT
Set FAL_KEY in the hosting provider's Secrets / Environment Variables panel.
Do not upload .env to GitHub or expose it to the browser.

API ROUTES
GET  /api/health
POST /api/upload            multipart/form-data field name: file
POST /api/generate          JSON: { "tool":"image", "prompt":"...", "input":{} }
GET  /api/jobs/:tool/:requestId

IMAGE MODEL
Default: fal-ai/flux/schnell
The model may incur charges. Check the provider's current model pricing before use.

MODEL INPUTS
For each additional model, read its official API page and set the corresponding
FAL_*_MODEL variable. The model's documented input fields must be passed inside
the input object. For example, image-to-video models commonly require an image_url;
a prompt-only video model may require a different model and fields.

Official docs:
- fal inference API: https://fal.ai/docs/api-reference/inference-api
- Queue API: https://fal.ai/docs/documentation/model-apis/inference/queue
- JavaScript client: https://fal.ai/docs/api-reference/client-libraries/javascript
- Upload media: https://fal.ai/docs/documentation/model-apis/fal-cdn
