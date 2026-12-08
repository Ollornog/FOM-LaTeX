---
id: ADR-4
type: Decision
title: One class for both guides, switched by guide=general|itm
status: erledigt
tags: [layout, itm]
created: 2026-12-08
---

**Context:** The faculties IT Management (Wirtschaftsinformatik) and Engineering have their own guide
(ITM 1.4). Page layout and font are the same as in LF; captions, the order of the back matter and
the place of the confidentiality clause and the declaration differ.

**Options:** two classes · one class with an option.

**Choice:** one class, option `guide`. The default is the general guide (LF), because it applies to
all programmes.

**Consequences:** each difference is a switch in the class and has a test of its own.
