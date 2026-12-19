---
status: pending
tags: []
subject: Anatomy
topic: Neck
up: 1111
---
# Lingual Nerve

### Origin and Formation
The lingual nerve is a major sensory branch arising from the posterior division of the Mandibular nerve (V3). It provides general sensory innervation to the tongue and serves as a vital conduit for parasympathetic and special sensory fibers that join it along its course.

### Course and Relations
*   **In the Infratemporal Fossa:** The nerve originates deep in the infratemporal fossa, where it is joined at an acute angle by the Chorda tympani nerve (a branch of the facial nerve).
*   **Relation to the Mandible:** It descends downwards and forwards, passing between the medial pterygoid muscle and the ramus of the mandible. It lies exceptionally close to the inner surface of the mandible near the roots of the third lower molar tooth.
*   **In the Submandibular Region:** The nerve enters the floor of the mouth and runs superficial (lateral) to the [[Hyoglossus muscle]].
*   **Relation to the Submandibular Ganglion:** Topographically, the [[Submandibular ganglion]] is suspended from the inferior aspect of the lingual nerve by two delicate roots. 
*   **Relation to the Submandibular Duct:** The lingual nerve has a very intimate "triple relation" with the submandibular (Wharton's) duct. It first lies lateral to the duct, then hooks under it, and finally ascends medial to it to enter the tongue. 

> [!warning] Diagram Alert
> course and relations of the lingual nerve showing its path over the hyoglossus muscle and its crossing with the submandibular duct

### Functional Components and Distribution
Through its own fibers and those of its hitchhiking companion (the chorda tympani), the lingual nerve distributes three distinct types of fibers:

| Fiber Type | Source | Distribution / Function |
| :--- | :--- | :--- |
| **General Somatic Afferent (Sensory)** | Mandibular nerve (V3) | Carries general sensations (pain, touch, temperature) from the anterior 2/3rd of the tongue, floor of the mouth, and lingual gingiva. |
| **Special Visceral Afferent (Taste)** | Chorda tympani (CN VII) | Carries special sensation of taste from the anterior 2/3rd of the tongue (excluding circumvallate papillae). |
| **General Visceral Efferent (Parasympathetic)** | Chorda tympani (CN VII) | Preganglionic secretomotor fibers that relay in the submandibular ganglion to supply the submandibular and sublingual salivary glands. |

### Clinical Anatomy
*   **Injury during Dental Extraction:** Because the lingual nerve lies directly against the periosteum of the mandible near the third molar, it is highly susceptible to injury during the surgical extraction of impacted lower wisdom teeth.
*   **Injury during Submandibular Gland Surgery:** The nerve can be inadvertently ligated or severed during the excision of the submandibular gland or removal of calculi from the submandibular duct due to their intimate crossing relationship.
*   **Effects of Lesion:** Complete transection of the lingual nerve distal to the joining of the chorda tympani results in:
    *   Loss of general sensation (touch, pain, temperature) in the anterior 2/3rd of the tongue.
    *   Loss of taste sensation in the anterior 2/3rd of the tongue.
    *   Decreased salivation from the ipsilateral submandibular and sublingual glands.
*   **Referred Pain:** Carcinoma or severe ulcers on the anterior 2/3rd of the tongue can cause referred pain to the lower teeth and the temporomandibular joint, as these structures share sensory pathways via the branches of the mandibular nerve.

### Surface Marking
The course of the lingual nerve can be marked on the side of the face by joining three points:
1.  **Point 1:** On the posterior part of the mandibular notch.
2.  **Point 2:** A little below and behind the last lower molar tooth.
3.  **Point 3:** Opposite the first lower molar tooth.
Drawing a curved line (concave upwards) between these points maps the nerve's trajectory.

### Mnemonic
To remember the sensory branches of the posterior division of the Mandibular nerve (V3):
*   **B A I L** out the jaw!
    *   **B**uccal nerve
    *   **A**uriculotemporal nerve
    *   **I**nferior alveolar nerve
    *   **L**ingual nerve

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
