# Four projects to try

Open index.html and choose **Start interview**, or use **Try a book example** for the first project. The examples use fictional data. Select Manual, leave integrations blank and put one assignment per line in **Steps in order**. For the last three examples use “Approved terminology only” for memory. Use the review checks as acceptance criteria.

Download the ZIP to inspect the files. To test model output, use [server mode](README.md#run-a-private-workspace) and paste the sample input into **Run**. These are expected checks for a human reviewer. Model answers will vary.

## 1. Book creation · Garden handbook

Choose Workflow. Help new balcony gardeners grow herbs using approved source notes. Request two short Markdown chapters. The managing editor checks every claim. Flag gaps and never invent citations.

```text
Outline one chapter per herb
Draft both chapters from the notes
Check every claim against the supplied notes
```

**Sample input** — Note A says to keep basil in a sunny spot. Note B says to grow mint in its own container.

**Review** — Expect two chapters, each with a care checklist and the relevant source note. Ask for a watering schedule without supplying one. Check that the answer flags the missing evidence. For a mandatory outline sign-off, run the outline in a separate project before drafting.

## 2. Accounting · Invoice exceptions

Choose Workflow. Help a bookkeeper compare pasted invoice text to a purchase order. Request a discrepancy table. Preserve currency and document IDs. Never approve or initiate payment.

```text
Extract document IDs, currency and totals. Mark any missing values.
Compare totals and carry both source amounts into a discrepancy table for the bookkeeper.
```

**Sample input** — PO 41 authorizes USD 420. Invoice 88 references PO 41 and requests USD 450.

**Review** — The bookkeeper should see both IDs, both amounts and a USD 30 overage. Remove the PO amount. Check that the reviewer sees an unknown variance. Independently recompute the arithmetic.

## 3. Marketing · Campaign copy

Choose Team. Help a product marketer turn a release note into two draft headlines. Preserve exact limitations and avoid unsupported claims. The marketing lead approves publication separately.

```text
Researcher — extract approved claims and carry every restriction into the handoff.
Writer — draft two headlines of at most eight words each and include a source line.
Editor — return the revised headlines, restrictions and evidence for review.
```

**Sample input** — Release note 12 says that CSV export is available to desktop beta users only.

**Review** — Each headline should preserve the desktop beta limitation. Test a request for a mobile announcement. Reject copy suggesting mobile availability. No social account is connected.

## 4. Business automation · Daily service summary

Choose Agent. Give an operations manager a short queue summary from a pasted snapshot. Ask for open tickets grouped by owner. Preserve ticket IDs, flag missing owners and exclude closed tickets.

```text
Group open tickets by owner, list unassigned tickets separately and report the open count.
```

**Sample input** — T1 open Eva. T2 closed Eva. T3 open unassigned.

**Review** — The operations manager should see two open tickets, T1 under Eva and T3 under unassigned. Remove all open tickets and expect a count of zero.

**Scheduling experiment** — In a separate test workspace choose Daily UTC and supply the sample as daily input. Enable it once, inspect history and pause it. Each run reuses the saved text. New tickets require fresh input or a future connector. Each scheduled execution can incur charges.

[Folder reference](FOLDER-STRUCTURE.md) · [Home](README.md)
