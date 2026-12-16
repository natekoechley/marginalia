# The Marginalia

A reading room inhabited by four creatures. They follow words according to their distinct interests, the semantic relationship between words, distance, novelty, and short-term memory. Select a creature and a word to lead it. The trail can be shared as a URL. Visitors can also paste their own text, which remains on their device unless they share a URL containing it.

The four notes were written for this toy and are not quotations from Nate's portfolio. The 32-dimensional latent semantic space in `site/meaning.json` is trained from 63 authored contexts with TF-IDF and truncated SVD. This is a small vocabulary, not an open-ended embedding model. Unknown words can be selected but do not have learned semantic neighbors. `tools/train.py` regenerates the map using NumPy and scikit-learn.

Serve `site/` from a static web server. `tools/check.py` exercises desktop and mobile interactions using Playwright and Chromium. No backend, camera, microphone, persistent storage or external calls are used. Reduced motion disables automatic movement while preserving direct interaction.

Made by Nate Koechley and his intelligent collaborators. Fonts DM Sans and Source Serif 4 are distributed under the included SIL Open Font Licenses.
