---
status: pending
tags: []
subject: Pathology
topic: Gastro-Intestinal Diseases
up: 579
---

# Peptic Ulcer Disease

### Definition
[[Peptic ulcers]] are chronic, remitting, and relapsing areas of degeneration and necrosis of the gastrointestinal mucosa exposed to acid-peptic secretions. They occur most commonly in the [[Parts of GI System|duodenum]] and the stomach (in a 4:1 ratio) and represent an imbalance between mucosal defensive factors and aggressive damaging forces.

### Common Sites of Involvement
Peptic ulcers can occur at any level of the alimentary tract exposed to [[Nitric Acid and Hydrochloric Acid|hydrochloric acid]] and [[pepsin]]. In decreasing order of frequency:
*   First portion of the duodenum (typically the anterior wall).
*   Antral region of the stomach (typically along the lesser curvature and posterior wall).
*   Lower oesophagus (associated with [[Gastro-oesophageal reflux Disease|gastroesophageal reflux disease]] or [[Barret's Oesophagus|Barrett's oesophagus]]).
*   Margins of a gastrojejunostomy.
*   [[Meckel's diverticulum]] (if it contains ectopic gastric mucosa).

### Etiology and Risk Factors
*   **[[Helicobacter pylori]] Infection:** The most significant factor. Found in 95–100% of patients with duodenal ulcers and 70–80% of patients with gastric ulcers.
*   **Non-steroidal anti-inflammatory drugs (NSAIDs):** Cause direct mucosal toxicity, endothelial damage, and decreased synthesis of protective [[prostaglandins]].
*   **Hypersecretion of Acid:** Conditions like [[Zollinger-Ellison syndrome]] (a gastrinoma or gastrin-producing tumor) lead to massive acid hypersecretion. 
*   **Genetic Factors:** Higher incidence observed in individuals with Blood group O and those with a family history. 
*   **Lifestyle and Habits:** Cigarette smoking, alcohol consumption, and dietary factors.
*   **Psychological Stress:** Anxiety, fatigue, and an ulcer-type personality can predispose to or exacerbate the disease.
*   **Endocrine Factors:** Associated with [[hyperparathyroidism]] and anterior pituitary adenomas.

### Pathogenesis
The fundamental mechanism is the disruption of the delicate balance between protective mucosal factors (mucus, bicarbonate, normal blood flow) and aggressive forces (gastric acid and pepsin).

#### Role of Helicobacter pylori
Helicobacter pylori colonizes the gastric mucosa and evades destruction through several specialized mechanisms:
*   **Urease secretion:** Generates free [[ammonia]], which neutralizes local gastric acid, favouring bacterial survival and colonization.
*   **Protease production:** Degrades the glycoprotein of the protective gastric mucus barrier.
*   **[[Phospholipases]]:** Damage surface [[Simple diffusion|epithelial cells]] and trigger the release of [[leukotrienes]] and [[eicosanoids]].
*   **Bacterial Cytotoxins:** Expresses cytotoxin-associated gene protein (CagA) and vacuolating cytotoxin (VacA), which induce epithelial injury and stimulate host release of pro-inflammatory cytokines (Interleukin-1, Interleukin-6, Interleukin-8, and Tumour necrosis factor-alpha).

### Morphology
#### Gross Features
*   **Appearance:** Usually solitary, small (1 to 2.5 cm, up to 4 cm), round-to-oval, and characteristically "punched-out".
*   **Margins:** Flat, straight, and in level with the surrounding mucosa. The mucosal folds classically converge or radiate towards the ulcer crater.
*   **Base:** Clean and smooth due to ongoing peptic digestion.

*Note on Malignancy:* A benign chronic peptic ulcer must be differentiated from a malignant gastric ulcer (ulcerated gastric carcinoma), which typically presents as a large, irregular, bowl-shaped lesion with heaped-up, elevated, and indurated margins. Chronic duodenal ulcers never turn malignant, while chronic gastric ulcers undergo malignant transformation in less than 1% of cases.

#### Microscopic Features
An active chronic peptic ulcer histologically demonstrates four distinct zones from the luminal surface to the base, known as the **Askanazy zones**:
1.  **Zone of fibrinoid necrosis:** The innermost floor of the ulcer, composed of a fibrinous exudate containing necrotic cellular debris and [[Functions of Blood|leukocytes]].
2.  **Zone of superficial exudative inflammation:** Shows active coagulative necrosis giving a smudgy, eosinophilic appearance, heavily infiltrated by [[Leukocyte Classification#Neutrophils|neutrophils]].
3.  **Zone of granulation tissue:** Composed of proliferating capillaries, [[Scleroderma|fibroblasts]], and a non-specific mononuclear inflammatory infiltrate.
4.  **Zone of cicatrisation (Fibrosis):** The deepest layer, consisting of dense fibrocollagenic scar tissue. Thick-walled, thrombosed, or sclerotic arteries may be seen crossing this zone.

> [!warning] Diagram Alert
> A cross-sectional microscopic view of a chronic peptic ulcer displaying the four distinct Askanazy zones resting on the muscularis propria

### Differences Between Duodenal and Gastric Ulcers

| Feature | Duodenal Ulcer | Gastric Ulcer |
| :--- | :--- | :--- |
| **Location** | First part of duodenum | Pyloric antrum of stomach |
| **Acid levels** | Hyperacidity is highly significant | Usually normal to low acid levels |
| **Blood group** | More common in Blood group O | More common in Blood group A |
| **Helicobacter pylori** | Present in 95–100% of cases | Present in 70–80% of cases |
| **Pain characteristics** | Relieved by food intake; wakes patient at night | Worsened by food intake |
| **Appetite and Weight** | Good appetite; patient tends to gain weight | Afraid to eat; patient experiences weight loss |
| **Vomiting** | Rare; patient may have "water brash" | Prominent feature; relieves pain |
| **Bleeding** | [[Melaena]] is more common than haematemesis | Haematemesis is more common than melaena |
| **Malignant potential** | Never turns malignant | Malignant transformation in <1% cases |

### Complications
To easily remember the major life-threatening complications of peptic ulcer disease, use the mnemonic **BOP**:
*   **B - Bleeding ([[Haemorrhage]]):** The most frequent complication (seen in 15–20% of patients). Erosion of underlying vessels can cause severe, life-threatening haematemesis or melaena. 
*   **O - Obstruction:** Healing of chronic ulcers causes fibrous scarring and edema. If near the pylorus, it causes [[pyloric stenosis]]; along the lesser curvature, it may cause an "hourglass" deformity of the stomach.
*   **P - Perforation:** A life-threatening late presentation responsible for two-thirds of ulcer-related deaths. The ulcer erodes through the entire wall, leaking contents and causing acute [[peritonitis]] and potential subphrenic abscess formation.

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
