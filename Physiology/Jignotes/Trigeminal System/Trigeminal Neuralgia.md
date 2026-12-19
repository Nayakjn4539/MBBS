---
status: pending
tags: []
subject: Physiology
topic: Trigeminal System
up: 1189
---

# Trigeminal Neuralgia

### Trigeminal Neuralgia (Tic Douloureux)

**Definition:** A severe, chronic condition of neuropathic pain characterized by spontaneous, episodic bursts of intense, stabbing, or "electric shock"-like facial pain. The pain is typically confined to the sensory distribution of one or more branches of the [[trigeminal nerve]] (cranial nerve V) and is usually unilateral. 

> [!warning] Diagram Alert
> anatomical distribution of the ophthalmic, maxillary, and mandibular branches of the trigeminal nerve on the human face, highlighting common trigger zones

#### Clinical Features
*   **Nature of Pain:** Sharp, lancinating, stabbing, or resembling sudden electrical shocks.
*   **Duration:** Episodes may last for only a few seconds at a time but can be highly repetitive or almost continuous during a flare-up.
*   **Trigger Zones:** Highly sensitive, localized areas on the face, mouth, or throat. Common locations include the cheek, nose, lip, oral mucosa, teeth, and scalp.
*   **Provocation:** Attacks are almost always set off by an innocuous mechanoreceptive stimulus (e.g., light touch, a breeze, washing the face, or chewing) rather than a direct pain stimulus. For instance, swallowing a bolus of food that brushes against a tonsil can trigger intense pain in the mandibular division of the fifth nerve.

#### Pathophysiology and Etiology
*   **Nerve Root Compression:** Most cases arise from mechanical damage or pulsatile compression of the trigeminal nerve roots or the trigeminal ganglion (Gasserian ganglion) by an aberrant blood vessel. Frequently implicated arteries include the vertebral artery or posterior inferior cerebellar artery.
*   **Nerve Irritation:** The chronic compression causes focal demyelination, nerve irritation, and degeneration, leading to ectopic impulse generation and episodic bursts of severe pain.
*   **Viral Origin:** Neuralgia can occasionally occur secondary to viral infections such as [[HSV Infection|herpes zoster]].
*   **Central Lesions:** In cases where peripheral surgical sectioning is unsuccessful, the underlying lesion causing the hyper-excitability may lie centrally within the sensory nucleus of the trigeminal nerve in the brainstem.

#### Diagnostic Mnemonic
> **"SHOCKS"** for Trigeminal Neuralgia features:
> **S**harp, stabbing pain
> **H**yperactive trigger zones
> **O**ne-sided (unilateral)
> **C**ompression by blood vessels (common underlying cause)
> **K**inetic triggers (chewing, speaking, light touch)
> **S**econds-long duration per pain episode

#### Management and Treatment
When pharmacological management with [[Teratology and prescribing in pregnancy#Analgesics|analgesics]] and specific nerve-stabilizing medications proves inadequate, several surgical interventions can be considered:

| Treatment Modality | Description / Mechanism |
| :--- | :--- |
| **Microvascular Decompression** | Also known as the Jannetta procedure. Involves surgically relocating the impinging artery away from the trigeminal nerve root to relieve pulsatile compression. This often completely resolves the neurological symptoms. |
| **Surgical Sectioning (Rhizotomy)** | Cutting the peripheral nerve from the hypersensitive area or sectioning the sensory root immediately inside the cranium. The motor root is selectively spared to preserve essential jaw movements. *Side effect:* Leaves the affected side of the face numb (anesthetic). |
| **Central Nucleus Lesioning** | For untreatable chronic facial pain, a precise surgical lesion may be created in the caudal sub-division of the spinal nucleus of the trigeminal nerve. |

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
