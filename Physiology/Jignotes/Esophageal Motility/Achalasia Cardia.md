---
status: pending
tags: []
subject: Physiology
topic: Esophageal Motility
up: 680
---
# Achalasia Cardia

**Definition:**
Achalasia Cardia literally translates to "failure to relax". It is a motility disorder of the esophagus characterized by the failure of the [[lower esophageal sphincter]] (LES) to relax properly during [[deglutition]] (swallowing), coupled with a severe decrease or absence of normal [[esophageal peristalsis]].

**Normal Physiology vs. Pathophysiology:**
*   *Normal state:* When food enters the esophagus, normal esophageal peristalsis propels the food bolus downward. Concurrently, the LES relaxes to allow smooth passage of the food into the stomach. This critical relaxation is mediated by the release of inhibitory neurotransmitters, primarily [[nitric oxide]] (NO) and vasoactive intestinal polypeptide (VIP), from vagal neurons in the [[enteric nervous system]].
*   *Pathologic state:* In Achalasia Cardia, the resting tone of the LES is abnormally high. There is a decrease or absence in the expression of neuronal NO synthase, resulting in a lack of nitric oxide and VIP release. Consequently, the LES fails to relax completely as the food bolus reaches it. 

> [!warning] Diagram Alert
> mechanism of achalasia showing failed LES relaxation and a massively dilated esophagus above the sphincter

**Clinical Features & Consequences:**
*   **Inadequate Emptying:** Food and liquids fail to empty properly into the stomach.
*   **Esophageal Dilation:** Due to the accumulation and stagnation of food over time, the esophagus stretches and becomes massively dilated.
*   **[[Dysphagia]]:** Patients experience persistent and significant difficulty with swallowing.

**Mnemonic for Achalasia Cardia:**
To easily remember the core features, think of **FAIL**:
*   **F**ailure of LES relaxation
*   **A**bsence of esophageal peristalsis
*   **I**ncreased resting LES tone
*   **L**oss of nitric oxide and VIP

**Comparison of Normal Esophageal Function vs. Achalasia**

| Feature | Normal Esophageal Motility | Achalasia Cardia |
| :--- | :--- | :--- |
| **Lower Esophageal Sphincter (LES) Tone** | Normal baseline tone | High resting tone |
| **Response to Deglutition** | Complete relaxation of the LES | Fails to relax completely |
| **Esophageal Peristalsis** | Present and coordinated | Absent or significantly decreased |
| **Key Neurotransmitters at LES** | Nitric Oxide (NO) and VIP | Deficient NO and VIP |
| **Gross Esophageal Structure** | Normal caliber | Massively dilated esophagus |

**Treatment and Management:**
Because the primary neural defect cannot currently be reversed, management is aimed at manually reducing the pressure at the LES so that gravity can assist in emptying the esophagus. 
*   **Pneumatic Dilation:** Mechanical stretching and tearing of the sphincter fibers using a specialized balloon dilator.
*   **Esophageal Myotomy:** Surgical incision of the esophageal muscle at the sphincter to physically release the high resting tension.
*   **[[Botulinum Toxin]] Injection:** Direct injection of botulinum toxin into the LES. This toxin works by inhibiting the release of [[acetylcholine]] (an excitatory neurotransmitter that promotes contraction), which relaxes the muscle and provides symptomatic relief that typically lasts for several months.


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
