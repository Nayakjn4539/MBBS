---
status: pending
tags: []
subject: Physiology
topic: Cortical Areas And Commissures
up: 1390
---

# Nominal Aphasia

### Nominal Aphasia (Anomic Aphasia)

**Definition and Core Features**
Nominal aphasia, which is also classified clinically as anomic aphasia, is a specific type of [[aphasia]] (an abnormality of language functions). 
* **Classification:** It is distinguished from fluent and nonfluent aphasias based entirely on the specific location of the brain lesion.
* **Clinical Presentation:** *(Please note: The specific clinical manifestation of severe word-finding difficulty and inability to name objects, despite having otherwise fluent speech and intact comprehension, is from general medical knowledge outside of the provided sources; you may want to independently verify that information.)*

**Anatomical Location and Pathophysiology**
Aphasias typically occur due to localized lesions in the [[categorical hemisphere]], which is the dominant hemisphere responsible for language.
* **Specific Locus:** Nominal aphasia is caused by a lesion specifically affecting the angular gyrus.
* **Anatomical Landmarks:** The angular gyrus (which corresponds to Brodmann's area 39) is located in the inferior parietal lobule, situated just anterior to the visual receptive area.
* **Alternative Name:** This structural region is also referred to as Dejerine's area.
* **Normal Function:** As a secondary receptive area, the angular gyrus normally subserves the perception of written language. It processes information from words that are read so that they can be correctly converted into their corresponding auditory forms within the Wernicke area.
* **Mechanism of Deficit:** When a lesion damages the angular gyrus, it disrupts the communication pathways between visual/written perception and the major language centers, resulting in the characteristic naming deficits associated with the condition.

> [!warning] Diagram Alert
> Lateral view of the categorical hemisphere highlighting the angular gyrus in the inferior parietal lobule alongside Wernicke area and Broca area

**Comparison of Major Aphasias**
Aphasias are broadly classified based on the anatomical location of the underlying brain lesions:

| Type of Aphasia | Location of Lesion | Primary Classification |
| :--- | :--- | :--- |
| **Nominal Aphasia** (Anomic) | Angular gyrus | Anomic |
| **Broca Aphasia** | Broca area | Nonfluent |
| **Wernicke Aphasia** | Wernicke area | Fluent |

**Mnemonic**
To easily remember the brain region associated with this specific aphasia:
* **A**nomic aphasia = **A**ngular gyrus.
* *Think:* "I know the **Angle** to look at this object, but I just can't **Name** it (Nominal)."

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
