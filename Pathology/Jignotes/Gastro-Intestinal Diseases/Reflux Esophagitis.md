---
status: pending
tags: []
subject: Pathology
topic: Gastro-Intestinal Diseases
up: 570
---

# Reflux Esophagitis

### Reflux Esophagitis (Gastroesophageal Reflux Disease / GERD)

**Reflux esophagitis** is a chronic diffuse erosive or ulcerative inflammation of the `esophageal mucosa resulting from prolonged exposure to acidic gastric contents. While the stratified squamous epithelium of the lower esophagus is generally quite resistant to injury, continuous and prolonged exposure to gastric acid eventually leads to significant mucosal damage.

#### Pathogenesis and Protective Mechanisms

Normally, the `esophageal lining is protected from acidic damage by two primary mechanisms:

1. **`Submucosal glands**: Abundant in the proximal and distal esophagus, these glands secrete protective `mucin and `bicarbonate.
2. **[[Lower esophageal sphincter]] (LES)**: The tone of the LES acts as a physical barrier that prevents the upward reflux of acidic `gastric contents.

The core pathogenesis of [[Gastro-oesophageal reflux Disease|gastroesophageal reflux disease]] revolves around decreased LES pressure, which allows the reflux to occur, and is influenced by a combination of genetic and environmental factors.

#### Aetiology and Predisposing Factors

Several conditions and lifestyle habits compromise the anti-reflux barriers, promoting `gastric acid regurgitation into the esophagus:

- Sliding `hiatus hernia.
- Heavy alcohol intake and smoking.
- Certain postures that favor gravity-assisted reflux.
- Conditions increasing intra-abdominal pressure: Pregnancy, [[ascites]], and obesity.
- Delayed [[gastric emptying]].
- Peristaltic disorders such as [[scleroderma]].

#### Clinical Features

Patients generally present with a constellation of classic symptoms reflecting mucosal irritation and dysmotility:

- `Heartburn.
- `Regurgitation.
- [[Dysphagia]] (difficulty swallowing) or odynophagia (painful swallowing).
- `Water brash (hypersalivation).
- A typical intermittent chest pain.

> **Mnemonic to remember Clinical Features: CHORD**
>
> - **C**hest pain (intermittent)
> - **H**eartburn
> - **O**dynophagia / Dysphagia
> - **R**egurgitation
> - **D**rooling (`Water brash` / hypersalivation)

#### Morphologic Features

##### Macroscopic / Endoscopic Findings

Endoscopic evaluation reveals a progression of mucosal changes based on disease severity:

- **Early Changes:** Erythema and red streaks are the earliest markers of the disease. The normal sharp demarcation between the pale squamous epithelium and pink columnar epithelium at the `junctional mucosa is lost.
- **Active Disease:** The affected distal `oesophageal mucosa appears red, erythematous, and friable, showing contact bleeding upon endoscope touch.
- **Advanced Cases:** Characterized by features of chronic injury such as nodularity, `strictures, `ulcerations, and erosions.

##### Microscopic / Histological Findings

Histopathological examination of the esophageal biopsy demonstrates classic inflammatory and architectural changes:

- **Epithelial Changes:** Basal cell hyperplasia and deep elongation of the `connective tissue papillae extending close to the surface epithelium.
- **Vascular Changes:** Dilated [[blood vessels]] are prominently seen within the `lamina propria.
- **Inflammatory Infiltrate:**
  - _Early stage:_ The mucosa and submucosa are infiltrated by polymorphs and [[Neutrophil Structure and Function|eosinophils]].
  - _Chronic stage:_ Marked by lymphocytic infiltration and fibrosis involving all layers of the `oesophageal wall.

| Feature                         | Reflux Esophagitis                                     | Eosinophilic Esophagitis (Differential)                                                                  |
| :------------------------------ | :----------------------------------------------------- | :------------------------------------------------------------------------------------------------------- |
| **Primary Inflammatory Cell**   | Mixed (Polymorphs, Lymphocytes, scattered Eosinophils) | Predominance of `Eosinophils`                                                                            |
| **Associated Clinical Profile** | Acid reflux, hiatus hernia, obesity                    | `Atopy, [[atopic dermatitis]], rhinitis, [[asthma]], peripheral [[Pulmonary Eosinophilia\|eosinophilia]] |
| **Key Symptoms**                | Heartburn, regurgitation                               | `Dysphagia`, symptoms of food impaction                                                                  |

_Note: A marked predominance of eosinophils should prompt the differential diagnosis of `eosinophilic esophagitis._

> [!warning] Diagram Alert
> Endoscopic and histological changes in Reflux Esophagitis showing basal cell hyperplasia, deep elongation of papillae, and inflammatory cellular infiltrate in the distal esophagus

#### Complications

If left untreated, prolonged reflux esophagitis can lead to severe structural and metaplastic consequences:

1.  **`Ulceration**.
2.  **Bleeding:** Presenting as `haematemesis (vomiting blood) or `melena (black, tarry stools).
3.  **`Stricture formation:** Due to progressive healing by fibrosis.
4.  **[[Barret's Oesophagus|Barrett's oesophagus]]:** A pre-malignant condition where the normal stratified squamous epithelium is replaced by metaplastic `columnar epithelium of the intestinal type as a response to prolonged injury. This creates a high-risk environment for dysplasia and subsequent [[adenocarcinoma]].

#### Diagnosis

- **X-ray:** May demonstrate associated structural defects like a `hiatus hernia` or strictures.
- **[[Pharyngeal Pouch and Zenker's Diverticulum#Endoscopy|Endoscopy]]:** The primary modality for directly visualizing mucosal erythema, erosions, and taking tissue biopsies for definitive histological confirmation.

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
