# Script: How a computer picks my next film: the dot product

Narration voice: Kokoro `bm_george` (British English, male, AI-generated). Each heading is one scene, in order; the text under it is what the voice says.

## 1. Hook

A computer just picked my next film, using one line of maths. Let me show you how.

## 2. Series

I'm Byron, and this is a new series: learning A.I. by building things you can actually use. After the core ideas, we'll build my own specialised language model, around the topics I love.

## 3. Films

First, every film becomes a list of numbers: how much history, action, romance and cookery it has. Gladiator is four, five, two, zero.

## 4. Ratings

Next, I rate what I've watched. My average is three and a half stars, so a five star film pulls my taste towards it, and a one star film pushes it away.

## 5. Taste

Add up every film times its weight, and you get my taste: big on action, history and romance, and a firm no to cookery.

## 6. Dot

To score a film I haven't seen, multiply the matching numbers and add them up. That's the dot product. Braveheart scores just over a hundred.

## 7. Cube

Picture three of those traits as a cube. Films pointing roughly the same way as my taste score high. MasterChef points away, so it scores below zero.

## 8. Ranking

Score every film, sort them, and the top ones become my suggestions. Braveheart first, then Pearl Harbor.

## 9. Catch

One catch: bigger numbers give bigger scores, even when arrows point the same way. Dividing by the arrows' lengths fixes that. It's called cosine similarity, and it's coming next.

## 10. Close

Follow along, and let's build it together.
