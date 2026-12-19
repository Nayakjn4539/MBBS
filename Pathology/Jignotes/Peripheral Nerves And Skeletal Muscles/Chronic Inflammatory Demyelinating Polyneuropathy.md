---
status: pending
tags: []
subject: Pathology
topic: Peripheral Nerves And Skeletal Muscles
up: 994
---

# Chronic Inflammatory Demyelinating Polyneuropathy

### Chronic Inflammatory Demyelinating Polyneuropathy (CIDP)

#### Overview and Classification
*   Chronic Inflammatory Demyelinating Polyneuropathy (CIDP) is a condition that falls under the category of **demyelinating polyneuropathy**.
*   It represents a spectrum of **chronic acquired demyelinating neuropathy**, which can sometimes manifest as a multifocal neuropathy involving simultaneous or sequential involvement of non-contiguous nerve trunks.
*   Unlike **[[Guillain-Barré Syndrome - Acute Inflammatory Demyelinating Polyneuropathy|Guillain-Barré syndrome]]**, which is the classical example of an *acute* demyelinating polyneuropathy with a probable autoimmune etiology, CIDP progresses chronically. 

#### Pathology and Morphology
*   **Mechanism:** The fundamental pathologic reaction of the peripheral nerve in CIDP is **segmental demyelination**. 
*   **Histological Hallmark:** On a **nerve biopsy**, CIDP characteristically demonstrates an **onion skin appearance**. This distinct morphological change is caused by repeated, sequential cycles of demyelination and remyelination, leading to the proliferation of [[Leprosy|Schwann cells]] that form concentric layers around individual axons.

> [!warning] Diagram Alert
> Illustration of a peripheral nerve cross-section under electron microscopy, showing a central axon surrounded by concentric, whorled layers of Schwann cell processes (onion bulb formation) typical of CIDP

#### High-Yield Pathology Integration: The "Onion Skin" Appearance
The **onion skin appearance** is a classic morphological pattern observed across various diseases and diagnostic modalities. 

| Organ/Investigation | Associated Disease/Condition |
| :--- | :--- |
| **Nerve biopsy** | Chronic Inflammatory Demyelinating Polyneuropathy (CIDP) |
| **Kidney biopsy / [[Blood vessels]]** | Malignant hypertension (due to hyperplastic intimal sclerosis) |
| **[[Liver biopsy]] / Bile ducts** | [[Primary sclerosing cholangitis]] |
| **Gross Appearance ([[Spleen]])** | [[Systemic Lupus Erythematosus]] (SLE) |
| **X-ray (Bone)** | [[Ewing's sarcoma]] (associated with t(11;22) translocation) |
| **Electron microscopy** | [[Tay-Sachs disease]] (whorled lysosomal inclusions) |

*Mnemonic to remember "Onion Skin" appearances in pathology:* **M**y **P**eripheral **N**erves **S**eem **E**xtra **T**hick
*   **M**alignant hypertension
*   **P**rimary sclerosing cholangitis
*   **N**erve biopsy in CIDP
*   **S**LE (Spleen)
*   **E**wing's sarcoma
*   **T**ay-Sachs disease

> **Clinical Supplement Notice:** *The following sections regarding the detailed clinical presentation, extended pathogenesis, diagnostic criteria, and management of CIDP contain supplemental medical information that is outside of the provided source texts. You may want to independently verify this information for clinical practice.*

#### Clinical Features
*   **Disease Course:** Insidious onset, progressing continuously or in a stepwise/relapsing-remitting pattern over a period of **greater than 2 months** (distinguishing it from acute neuropathies).
*   **Motor Symptoms:** Symmetrical weakness that characteristically involves both **proximal and distal skeletal muscles**.
*   **Sensory Symptoms:** Sensory ataxia, numbness, and tingling due to large-fiber sensory nerve damage.
*   **Reflexes:** Global **areflexia** or marked hyporeflexia is a nearly universal finding.

#### Extended Pathogenesis
*   CIDP is an **autoimmune disease** driven by both cellular ([[T Cells|T-cells]]) and humoral (autoantibodies) immune responses targeting components of the **myelin sheath**.
*   [[Macrophages]] strip the myelin away from the axons, leading to conduction block and severely slowed nerve conduction velocities. Over time, secondary axonal degeneration can occur, which correlates with permanent disability.

#### Diagnosis
1.  **Nerve Conduction Studies (NCS) & Electromyography (EMG):** The gold standard for diagnosis. It demonstrates demyelination (e.g., significantly decreased conduction velocity, prolonged distal motor latencies, conduction blocks, and abnormal temporal dispersion).
2.  **[[Cerebrospinal fluid]] (CSF) Analysis:** Demonstrates classic **albuminocytologic dissociation** (elevated CSF protein levels without a significant increase in the white blood cell count).
3.  **Nerve Biopsy:** Usually reserved for atypical cases where electrophysiology is inconclusive. Confirms diagnosis by showing mononuclear inflammatory infiltrates, segmental demyelination, and the classic onion bulb formations.

#### Management
*   **First-line therapies** aim to modulate or suppress the aberrant immune response:
    *   **[[Immunoglobulins|Intravenous Immunoglobulin]] (IVIg)**
    *   **Plasmapheresis** (Plasma exchange)
    *   **Corticosteroids** 
*   *Note:* Unlike Guillain-Barré syndrome, which typically does not respond to steroids, CIDP is highly responsive to long-term corticosteroids.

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
