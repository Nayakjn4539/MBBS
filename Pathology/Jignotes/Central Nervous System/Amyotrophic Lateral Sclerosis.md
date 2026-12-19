---
status: pending
tags: []
subject: Pathology
topic: Central Nervous System
up: 1061
---

# Amyotrophic Lateral Sclerosis

### Amyotrophic Lateral Sclerosis (ALS)

**Overview and Pathogenesis**
Amyotrophic lateral sclerosis (ALS) is a progressive neurodegenerative disease affecting the [[motor unit]]. The pathogenesis of ALS distinctly involves dual degeneration within the central nervous system:
*   **Upper motor neuron involvement:** Caused by the continuous degeneration of the [[lateral corticospinal tract]].
*   **Lower motor neuron involvement:** Driven by the progressive destruction of the anterior horn cell within the spinal cord.

Most cases of amyotrophic lateral sclerosis are sporadic and typically arise in middle-aged adults. 

> [!warning] Diagram Alert
> Cross section of the spinal cord highlighting bilateral degeneration of the anterior horn cells and the lateral corticospinal tracts

**Clinical Manifestations**
Because ALS involves both the upper and lower levels of the motor pathways, the clinical presentation is a classic blend of upper and lower motor neuron signs.
*   **Early Signs:** The initial presentation frequently features [[atrophy]] and weakness of the hands.
*   **Lower Motor Neuron (LMN) Signs:** Damage to the anterior horn cell causes denervation atrophy, which manifests clinically as a combination of muscular weakness and reduced muscle bulk. A highly characteristic LMN finding in ALS is the presence of fasciculations (visible muscle twitches), which are particularly noted in the muscles of the shoulder and the tongue.
*   **Upper Motor Neuron (UMN) Signs:** Lateral corticospinal tract degeneration leads to classic UMN signs, including spastic paralysis, hyperreflexia, increased [[muscle tone]], and a positive Babinski sign.

**Clinical and Diagnostic Features of ALS**

| Sign Category | Clinical Findings | Anatomic Lesion Site |
| :--- | :--- | :--- |
| **Upper Motor Neuron** | Spastic paralysis, hyperreflexia, increased muscle tone, positive Babinski sign. | Lateral corticospinal tract. |
| **Lower Motor Neuron** | Denervation atrophy, muscular weakness, reduced muscle bulk, fasciculations of shoulder/tongue. | Anterior horn cell. |

**Differential Diagnosis**
A critical diagnostic feature of amyotrophic lateral sclerosis is the complete lack of sensory impairment. The preservation of sensation is an extremely important clinical clue that distinguishes ALS from [[syringomyelia]], another spinal cord disorder which typically presents with both motor deficits and a characteristic loss of pain and temperature sensation. 

> **Mnemonic for ALS Pathology**
> **A**myotrophic **L**ateral **S**clerosis = **A**nterior horn (LMN signs) + **L**ateral corticospinal tract (UMN signs) **S**clerosis.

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
