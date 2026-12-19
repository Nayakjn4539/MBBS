---
status: pending
tags: []
subject: Pathology
topic: Peripheral Nerves And Skeletal Muscles
up: 996
---

# Vasculitis-Associated Neuropathy

**Overview and Pathogenesis**
Vasculitis-associated neuropathy represents a group of peripheral nerve disorders resulting from the inflammatory destruction of the blood vessels that supply the peripheral nerves (the vasa nervorum). 

*   **Mechanism:** Inflammation of the blood vessel walls leads to structural weakening, luminal narrowing, and [[thrombosis]]. This vascular occlusion severely compromises blood flow, resulting in ischemic injury to the nerve.
*   **Result:** The subsequent ischemic atrophy triggers the patchy or diffuse death of nerve fibers, classically presenting as axonal degeneration (or [[Wallerian degeneration]]).

> [!warning] Diagram Alert
> flowchart showing the sequence of events from immune-mediated vascular inflammation to thrombosis, resulting in ischemic injury to the vasa nervorum and subsequent axonal degeneration

### Clinical Presentation
*   **Mononeuritis Multiplex (or Mononeuropathy Multiplex):** This is the hallmark clinical presentation of ischemic nerve damage driven by vasculitis. It involves the asynchronous, multifocal involvement of isolated, individual peripheral nerves. 
*   **Polyneuropathy:** Over time, as multiple peripheral nerves become affected and the lesions coalesce, the disease can clinically resemble a generalized, symmetric distal polyneuropathy.
*   **Symptoms:** Patients typically present with localized sensory deficits, neuropathic pain, and motor weakness corresponding to the distribution of the infarcted nerves. These neurologic disturbances frequently accompany other systemic signs of [[vasculitis]] (e.g., fever, myalgias, skin lesions, and arthralgias).

### Major Associated Vasculitic Syndromes
Several systemic vasculitides are known to affect the peripheral nerves through ischemic damage. 

| Vasculitic Syndrome | Key Pathologic Characteristics |
| :--- | :--- |
| **[[Polyarteritis Nodosa]] (PAN)** | A systemic necrotizing vasculitis of small- to medium-sized muscular arteries. It is the classic cause of mononeuritis multiplex. The vessels exhibit transmural inflammation and characteristic fibrinoid necrosis. |
| **[[Systemic Lupus Erythematosus]] (SLE)** | Peripheral neuropathy is seen in up to 15% of patients with SLE. It is driven by immune complex deposition leading to acute necrotizing vasculitis of the supplying vessels. |
| **[[Churg-Strauss Syndrome]]** | An [[Vasculitis\|ANCA-associated vasculitis]] (frequently p-ANCA positive) characterized by necrotizing vasculitis with [[Pulmonary Eosinophilia\|eosinophilia]], granulomas, and bronchial asthma. It frequently involves peripheral nerves. |
| **[[Microscopic Polyangiitis]]** | A small-vessel necrotizing vasculitis associated with p-ANCA, featuring fragmentation of neutrophils (leukocytoclasia) in and around the blood vessel walls. |

### Morphologic Features
The diagnosis is often confirmed via a nerve biopsy (frequently the sural nerve, sometimes combined with an adjacent muscle biopsy).

*   **Vascular Lesions:** Biopsies reveal segmental transmural necrotizing inflammation of the small epineurial arteries and arterioles supplying the nerve.
*   **Fibrinoid Necrosis:** The affected vessel walls exhibit a brightly eosinophilic, structureless, hyaline-like material, accompanied by a mixed inflammatory infiltrate composed of neutrophils (in acute stages) and [[lymphocytes]] or [[macrophages]] (in later stages).
*   **Nerve Parenchyma Changes:** Shows classic signs of ischemic damage. There is a patchy, multifocal loss of myelinated nerve fibers reflecting axonal degeneration, directly corresponding to the distribution of the compromised blood vessels.

> **Mnemonic:** To easily recall the major causes of vasculitis that lead to nerve damage, think **"Nerve SNAP"**:
> **S** - **Systemic Lupus Erythematosus** (SLE)
> **N** - **Necrotizing vasculitis** (the underlying pathologic process)
> **A** - **ANCA-associated vasculitis** (e.g., Churg-Strauss syndrome, Microscopic polyangiitis)
> **P** - **Polyarteritis nodosa** (PAN - the classic cause of mononeuritis multiplex)

---

```dataviewjs
const current = dv.current();

if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);
    if (!isNaN(upValue)) {
        const subjectFolder = current.file.folder.split("/")[0];
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        const currentIndex = series.findIndex(p => p.file.path === current.file.path);
        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        let nav = "---\n**";
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }
        nav += "** &emsp; | &emsp; **";
        if (nextPage) {
            nav += `[[${nextPage.file.path}|${nextPage.up}. ${nextPage.file.name}]] →`;
        } else {
            nav += `End of Subject ⏺`;
        }
        nav += "**";
        dv.paragraph(nav);
    } else {
        dv.paragraph("ℹ️ *Enter a decimal or integer in the 'up' property to enable navigation.*");
    }
}
```
---
