# Script: Why bigger isn't better: cosine similarity

Narration voice: Kokoro `bm_george` (British English, male, AI-generated). Each heading is one scene, in order; the text under it is what the voice says.

## 1. Hook

These two arrows point exactly the same way, yet one scores a hundred times higher. Today, we fix that.

## 2. Series

I'm Byron, and this is episode two of learning A.I. by building things you can actually use.

## 3. Idea

Cosine similarity divides the dot product by the length of each arrow. Now size no longer matters, and the score always lands between minus one and one.

## 4. Worked

My taste arrow has a length of about 18.3, and Braveheart about 7.7. Divide the dot product by both, and Braveheart scores about 0.72.

## 5. Python

In Python it takes a few lines. Zip pairs up the matching numbers, and the real output matches the maths.

## 6. Ranking

Rank every film by cosine instead. Braveheart and Pearl Harbor still lead, because my film arrows are all a similar size.

## 7. Fixed

And the two arrows from the start? Both now score exactly one. Only the direction counts.

## 8. Close

Follow along, and let's keep building.
