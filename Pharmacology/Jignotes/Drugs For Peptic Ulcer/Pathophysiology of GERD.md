---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Peptic Ulcer
up: 785
---

# Pathophysiology of GERD

### Pathophysiology of Gastroesophageal Reflux Disease

[[Gastro-oesophageal reflux Disease|Gastroesophageal reflux disease]] (GERD) occurs when stomach acid and other gastric contents continuously reflux into the esophagus. This backflow leads to [[inflammation]], heartburn, and pain because the esophageal mucosa lacks the robust protective lining that defends the stomach against acid. 

> [!warning] Diagram Alert
> flowchart showing the progression from transient lower esophageal sphincter relaxation to mucosal erosion and eventually barretts esophagus

#### Core Mechanisms

The primary physiological barrier preventing the reflux of stomach contents is the tone of the [[lower esophageal sphincter]]. When this barrier is compromised, GERD develops through two primary mechanisms:
1. **Functional Causes (Most Common):** The majority of cases result from a functional loss of tone or inappropriate, transient relaxation of the lower esophageal sphincter in the absence of swallowing.
2. **Anatomical Causes:** Structural defects, such as a hiatus hernia, mechanically disrupt the integrity of the gastroesophageal junction and facilitate acid reflux.

#### Exacerbating Factors

Several physiological, dietary, and pharmacological factors can worsen the pathophysiology of GERD by either reducing sphincter tone or pushing contents upward. Symptoms are notoriously aggravated when the patient is lying flat or stooping, and after eating large meals or ingesting hot drinks. 

| Category | Specific Factors | Mechanism |
| :--- | :--- | :--- |
| **Increased Intra-abdominal Pressure** | [[Obesity]], pregnancy, big meals, tight clothing | Physically forces gastric contents upward against the lower esophageal sphincter. |
| **Dietary and Lifestyle** | Fatty meals, smoking, alcohol, coffee | Induces relaxation or decreases the inherent tone of the lower esophageal sphincter. |
| **Hormonal Influences** | [[Progesterone]] | Decreases the tone of the lower esophageal sphincter, contributing heavily to GERD during pregnancy. |
| **Pharmacological Agents** | [[Antidepressant Drugs\|Tricyclic antidepressants]], anticholinergic drugs | Relaxes smooth muscle, reducing the tone of the lower esophageal sphincter. |
| **Other Medical Conditions** | [[Achalasia Cardia\|Achalasia]] | Alters normal esophageal motility and sphincter dynamics. |

#### Clinical Manifestations

The clinical presentation of GERD is broadly categorized into typical gastrointestinal symptoms and atypical extraesophageal symptoms.

*   **Typical Symptoms:**
    *   **Heartburn:** Often radiates to the back and worsens with postural changes.
    *   **Acid eructation:** The sensation of stomach contents coming back up the food pipe.
    *   **[[Dysphagia]] and Odynophagia:** Difficulty and pain on swallowing due to mucosal irritation.
*   **Atypical (Extraintestinal) Symptoms:**
    *   Acid reflux can irritate the upper respiratory tract, leading to atypical presentations such as noncardiac chest pain, [[asthma]], laryngitis, and [[chronic cough]].
    *   Other ear, nose, and throat conditions may also arise from chronic micro-aspiration of acid.

#### Complications of Chronic GERD

If left untreated, chronic exposure of the esophageal mucosa to gastric acid can lead to severe structural and cellular changes.

*   **[[Esophagitis]] and Erosions:** Chronic inflammation causes visible mucosal damage, erosions, and esophageal ulcers.
*   **Stricture formation:** Healing of chronic ulcers can lead to fibrosis and narrowing of the esophageal lumen.
*   **[[Barrett's esophagus]] (Barrett's metaplasia):** A critical premalignant condition where the normal squamous epithelium of the lower esophagus is replaced by intestinal columnar epithelium. 
*   **Esophageal adenocarcinoma:** Barrett's esophagus carries a small but highly significant risk of transforming into [[Alcohol - Acute and Chronic|esophageal cancer]].

#### 💡 Easy-to-Remember Mnemonic: **REFLUX**
To remember the core pathophysiological concepts and risks of GERD:
*   **R** - **R**elaxation of the lower esophageal sphincter
*   **E** - **E**sophageal mucosa lacks a protective lining
*   **F** - **F**atty meals and functional loss of tone
*   **L** - **L**ying flat or stooping aggravates pain
*   **U** - **U**lcers and extraesophageal symptoms (like chronic cough)
*   **X** - e**X**tra intra-abdominal pressure (e.g., obesity, pregnancy)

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
