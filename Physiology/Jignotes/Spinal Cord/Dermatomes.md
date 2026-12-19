---
status: pending
tags: []
subject: Physiology
topic: Spinal Cord
up: 1153
---

# Dermatomes

A **dermatome** is defined as a specific "segmental field" of the skin that is exclusively innervated by the sensory fibers of a single spinal nerve and its corresponding [[dorsal root ganglion]].

#### Key Anatomical Characteristics
*   **Overlap:** There is substantial overlap of innervation between adjacent dermatomes. Because of this sensory sharing, the functional borders between them are not distinctly sharp.
*   **Cervical Exception:** The C1 spinal nerve typically has little to no sensory component. Therefore, it does not have a well-defined dermatome on the body surface.
*   **Face and Head:** The unmarked anterior portions of the head and face on a standard dermatomal map are not supplied by spinal nerves. Instead, they receive their sensory innervation from cranial nerves, primarily the **[[trigeminal nerve]]**.

#### Embryological Significance and Segmental Mapping
The distribution of dermatomes across the body directly reflects the embryological development and migration of tissues in the fetus:
*   **Anal region:** Corresponds to the most distal spinal cord segment, the **S5 dermatome**. Embryologically, this represents the tail region of the developing body.
*   **Lower extremities:** The legs originate embryologically from the lumbar spinal segments and upper sacral spinal segments (**L2 to S3**), rather than the distal sacral segments. 

> [!warning] Diagram Alert
> Map of the human body showing the specific segmental distribution of dermatomes across the anterior and posterior skin surfaces, with distinct regions marked for cervical, thoracic, lumbar, and sacral levels

#### Clinical Applications of Dermatomes

**1. Localizing Neurological Lesions**
A detailed dermatomal map is an essential clinical tool for identifying the level of a spinal cord injury, nerve root lesion, or spinal cord tumor. When peripheral sensations are disturbed (e.g., anesthesia, paresthesia), the precise pattern of sensory loss directly correlates with the specific segment of the spinal cord or the specific spinal nerve that is damaged. 

**2. [[HSV Infection|Herpes Zoster]] ([[Shingles]])**
*   **Pathophysiology:** This painful condition is caused by the reactivation of the herpes zoster virus (the same virus responsible for chickenpox). During the initial infection, the virus invades and remains latent for years within a dorsal root ganglion or cranial nerve ganglion.
*   **Clinical Presentation:** When reactivated due to changes in immune status, the virus travels peripherally down the sensory axons. It produces a painful, itchy rash strictly confined to one side of the body.
*   **Distribution:** The rash presents in a highly characteristic, belt-like dermatomal distribution corresponding exactly to the territory of the infected dorsal root ganglion.

**3. [[Referred Pain]] and the Dermatomal Theory**
[[Visceral pain]] is notoriously diffuse, poorly localized, and frequently radiates to somatic structures located at a distance from the diseased organ. The **Dermatomal Theory** explains this phenomenon:
*   **Mechanism:** Visceral pain is referred to the surface of the body that developed from the same embryonic segment (and thus the same dermatome) as the originating visceral organ. This occurs due to the convergence of visceral and somatic afferent fibers on the same second-order neurons in the spinothalamic tract.
*   **Classic Example (Cardiac Ischemia):** The [[heart]] originates embryologically in the neck and upper thorax. Its visceral pain fibers pass upward along sympathetic sensory nerves and enter the spinal cord between segments **C3 and T5**. Consequently, the pain of an acute [[Myocardial Infarction)|myocardial infarction]] is typically referred to the C3-T5 dermatomes, presenting as pain in the side of the neck, over the shoulder, across the pectoral muscles, and down the inner aspect of the left arm.

#### Table: Key Dermatomal Landmarks and Clinical Correlates

| Anatomical Region | Associated Spinal Segments | Clinical Notes |
| :--- | :--- | :--- |
| **Heart (Referred Pain)** | C3 – T5 | Pain radiates to left neck, shoulder, and inner arm during myocardial infarction. |
| **Lower Extremities** | L2 – S3 | Marks the embryologic origin of the legs. |
| **Anal Region** | S5 | Represents the most distal portion of the embryonic body. |
| **Face and Head** | Trigeminal Nerve | Region governed by non-spinal sensory innervation. |

#### Mnemonic
To easily recall the mapping of the key dermatomes mentioned above, use this rhyme:
*   *"**C3 to T5** keeps the **heart** alive."* (Cardiac referred pain)
*   *"**L2 to S3** keeps the **legs** moving free."*
*   *"**S5** keeps the **anus** alive."* (The most distal dermatome)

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
