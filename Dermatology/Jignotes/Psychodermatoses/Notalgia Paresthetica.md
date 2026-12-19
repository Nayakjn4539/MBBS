---
status: pending
tags: []
subject: Dermatology
topic: Psychodermatoses
up: 317
---

# Notalgia Paresthetica

#### Overview and Pathophysiology
Notalgia paresthetica is a localized, unilateral sensory neuropathy that primarily affects the skin of the back. It is classified as a neurocutaneous disorder driven by focal sensory nerve dysfunction, leading to highly localized symptoms. 

#### Anatomical Distribution
*   **Location:** The condition is characteristically found in the infrascapular region (just below and medial to the shoulder blade).
*   **Nerve Involvement:** It specifically follows the sensory distribution of the second to sixth thoracic spinal nerves (T2-T6).

> [!warning] Diagram Alert
> illustration of the human back highlighting a unilateral infrascapular patch spanning the T2 to T6 dermatomes, demonstrating a localized hyperpigmented lesion

#### Clinical Presentation
Patients with this [[Demyelinating Neuropathies|neuropathy]] present with a specific constellation of sensory and cutaneous findings localized precisely to the affected dermatomes:
*   **Infrascapular pruritus:** Intense, localized itching.
*   **Burning pain:** A hallmark neuropathic pain sensation.
*   **[[Hyperalgesia]]:** An abnormally heightened sensitivity to painful stimuli in the affected area.
*   **Tenderness:** Discomfort or pain upon physical palpation of the skin.
*   **Cutaneous Signs:** A classic visual finding is a visible pigmented patch strictly localized to the area of the itch. This is most often caused by secondary postinflammatory changes due to chronic scratching, rubbing, and friction applied by the patient to relieve the pruritus.

#### Summary of Clinical Features

| Feature Category | Description |
| :--- | :--- |
| **Primary Classification** | Unilateral sensory neuropathy |
| **Typical Location** | Infrascapular region |
| **Nerves Affected** | T2 to T6 thoracic spinal nerves |
| **Sensory Symptoms** | Pruritus, burning pain, hyperalgesia, localized tenderness |
| **Visible Skin Changes** | Localized pigmented patch (secondary to friction/inflammation) |

#### 🧠 Mnemonic for Notalgia Paresthetica
To remember the location, nerve involvement, and hallmark symptoms, use the phrase **"ITCH T2-T6"**:
*   **I**nfrascapular location
*   **T**enderness
*   **C**olor change (localized pigmented patch)
*   **H**yperalgesia & burning pain
*   **T2-T6** thoracic spinal nerves

***

*Note: The provided sources contain limited information on this topic (ending abruptly mid-sentence regarding the postinflammatory cause of pigmentation). The following supplementary information on disease management is not from your sources and should be independently verified to round out your exam-ready understanding:*

*   *Underlying Etiology: The neuropathy often stems from spinal nerve impingement caused by degenerative changes in the thoracic spine (such as osteoarthritis or herniated discs).*
*   *Therapeutic Approach: First-line treatments frequently include topical capsaicin, topical anesthetics (like lidocaine), or topical steroids. Refractory cases may require oral neuromodulators (like gabapentin or pregabalin), botulinum toxin injections, or physical therapy aimed at cervical/thoracic spinal decompression.*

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
