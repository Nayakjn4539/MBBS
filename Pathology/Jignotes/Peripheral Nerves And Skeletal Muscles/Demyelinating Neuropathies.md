---
status: pending
tags: []
subject: Pathology
topic: Peripheral Nerves And Skeletal Muscles
up: 992
---

# Demyelinating Neuropathies

**Demyelinating neuropathies** represent a group of disorders affecting the [[Peripheral Nervous System]] where the primary pathogenic target is the Schwann cell or its myelin sheath. This results in segmental demyelination while leaving the underlying axon relatively intact initially.

#### Pathogenesis of Segmental Demyelination
Segmental demyelination is one of the three main types of degenerative processes in the peripheral nerves (alongside [[Wallerian degeneration]] and axonal degeneration). 
*   **Mechanism of Injury:** The primary insult targets the myelin sheath or the [[Leprosy|Schwann cells]] directly, which leads to the breakdown and loss of myelin over isolated internodal segments.
*   **Phagocytosis:** [[Macrophages]] are recruited to the site of injury to clear the myelin debris.
*   **Axonal Sparing:** The axon remains intact, which allows for a potentially faster recovery compared to primary axonal injury.
*   **Remyelination:** Surviving Schwann cells divide and remyelinate the bare axonal segments. However, the newly formed internodes are shorter and the myelin is thinner than the original sheath, altering the physiological properties of the nerve conduction.

> [!warning] Diagram Alert
> visual flowchart demonstrating the stages of segmental demyelination highlighting the loss of myelin with relative sparing of the axon, followed by remyelination with shorter internodes

---

#### Acute Inflammatory Demyelinating Polyneuropathy (AIDP) / Guillain-Barré Syndrome
[[Guillain-Barré Syndrome - Acute Inflammatory Demyelinating Polyneuropathy|Guillain-Barré syndrome]] (GBS) is the classic and most common example of an acute demyelinating polyneuropathy. 

*   **Etiology:** It is a post-infectious, autoimmune-mediated disorder. The immune system generates antibodies against an infectious agent that cross-react with specific epitopes on the myelin sheath or Schwann cells (molecular mimicry).
*   **Clinical Presentation:** Patients typically present with an acute, rapidly progressive, ascending flaccid paralysis and sensory disturbances. Autonomic dysfunction may also be present. 
*   **Laboratory Diagnosis:** The hallmark laboratory finding is the presence of albuminocytologic dissociation upon [[cerebrospinal fluid]] (CSF) examination. This refers to markedly increased CSF proteins without a significant increase in the cell count (pleocytosis).
*   **Morphology:** Histological examination reveals intense infiltration of the peripheral nerves by macrophages and [[lymphocytes]], accompanied by extensive segmental demyelination.

**Mnemonic for GBS clinical features:**
*   **G** – **G**radual ascending paralysis
*   **B** – **B**ilateral and symmetrical
*   **S** – **S**ignificant protein increase in CSF (albuminocytologic dissociation)

---

#### Chronic Inflammatory Demyelinating Polyneuropathy (CIDP)
[[Chronic Inflammatory Demyelinating Polyneuropathy]] (CIDP) represents part of the spectrum of chronic acquired demyelinating neuropathies. 

*   **Clinical Course:** Unlike the acute and self-limiting course of GBS, CIDP is characterized by a chronic, relapsing-remitting, or progressive course spanning months to years.
*   **Morphology and Nerve Biopsy:** The hallmark finding on a nerve biopsy (often the sural nerve) is the onion skin appearance or onion bulb formation. 
    *   *Pathogenesis of Onion Bulbs:* This structure forms as a consequence of repetitive, cyclical episodes of demyelination and remyelination. Redundant layers of proliferating Schwann cell processes and collagen concentrically wrap around the thinly myelinated or demyelinated axon, creating a thickened nerve (hypertrophic neuropathy) that resembles an onion on cross-section.

---

#### Other Causes of Demyelinating Neuropathies
*   **Toxic/Infectious:** Diphtheritic neuropathy caused by the exotoxin of *Corynebacterium diphtheriae* can lead to severe segmental demyelination along with other systemic effects like [[myocarditis]].
*   **Hereditary Neuropathies:** Certain genetic disorders, such as specific subtypes of [[Charcot-Marie-Tooth disease]], present as chronic demyelinating polyneuropathies characterized by lifelong cycles of demyelination and remyelination, often forming prominent onion bulb structures.

---

#### Comparison of the Major Immune-Mediated Demyelinating Neuropathies

| Feature | Guillain-Barré Syndrome (AIDP) | Chronic Inflammatory Demyelinating Polyneuropathy (CIDP) |
| :--- | :--- | :--- |
| **Onset** | Acute (days to weeks) | Chronic (months to years) |
| **Clinical Course** | Monophasic; rapid peak followed by recovery | Progressive, relapsing-remitting, or stepwise |
| **Pathological Hallmark** | Segmental demyelination with dense macrophage infiltrate | Repetitive demyelination/remyelination forming onion skin appearance |
| **CSF Findings** | Classic albuminocytologic dissociation | Elevated protein, but to a lesser extent; mild pleocytosis may occur |
| **Nerve Enlargement** | None | May exhibit palpable nerve hypertrophy |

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
