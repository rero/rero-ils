// SPDX-FileCopyrightText: Fondation RERO+
// SPDX-License-Identifier: AGPL-3.0-or-later

// Replace the images which cannot be loaded by their data-placeholder image.

function showPlaceholder(image) {
  const { placeholder } = image.dataset;
  // the placeholder is used only once, to avoid a loop if it cannot be loaded either
  if (placeholder) {
    delete image.dataset.placeholder;
    image.src = placeholder;
  }
}

// error events do not bubble: listen to them during the capture phase
document.addEventListener('error', (event) => {
  if (event.target instanceof HTMLImageElement) {
    showPlaceholder(event.target);
  }
}, true);

// images which failed before this script was loaded: decode() fails only for
// broken images, unlike naturalWidth which is 0 for some valid SVG images
document.querySelectorAll('img[data-placeholder]').forEach((image) => {
  if (image.complete) {
    image.decode().catch(() => showPlaceholder(image));
  }
});
