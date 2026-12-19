---
status: pending
tags: []
subject: Pathology
topic: Environmental And Nutritional Diseases
up: 318
---

# Effects of Tobacco

### Overview of Tobacco Exposure

Tobacco smoking is universally recognized as the single most prevalent and readily preventable cause of human morbidity and mortality. It includes the use of cigarettes, cigars, pipes, beedis, and reverse smoking, alongside smokeless forms such as snuff and chewing tobacco. The dangers of smoking extend beyond the direct user; passive inhalation (`second-hand smoke) significantly escalates the risk of `lung cancer and cardiovascular ailments in nonsmokers.

### Major Constituents of Tobacco Smoke

Tobacco smoke is a highly complex, toxic mixture containing over 7000 chemicals, of which more than 60 are established `carcinogens.

| Constituent                                                        | Primary Pathophysiologic Effect                                                                                                                             |
| :----------------------------------------------------------------- | :---------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **`Tar**                                                           | Direct `carcinogenesis.                                                                                                                                     |
| **`Polycyclic aromatic hydrocarbons** (e.g., `Benzo[a]pyrene)      | Potent `carcinogenesis`; strongly linked to `lung cancer` and `oral cancer.                                                                                 |
| **`Nitrosamines** (e.g., NNK, NNN)                                 | Potent `carcinogenesis`; implicated in [[pancreatic carcinoma]] and esophageal carcinoma.                                                               |
| **[[Nicotine]]**                                                   | Strongly addictive alkaloid; binds `nicotinic acetylcholine receptors to release [[catecholamines]]. Promotes tumor progression and ganglionic stimulation. |
| **`Aromatic amines** (e.g., 4-Aminobiphenyl, `2-naphthylamine) | Excreted through urine; strongly linked to urinary bladder carcinoma.                                                                                   |
| **[[Carbon monoxide]]**                                            | Binds hemoglobin forming `carboxyhemoglobin, leading to impaired oxygen transport and systemic [[hypoxia]].                                                 |
| **[[Cleaning Agents\|Formaldehyde]]** and **`Oxides of nitrogen**  | Extreme toxicity to respiratory cilia and direct `mucosal irritation.                                                                                       |
| **`Phenol**                                                        | Acts as a tumor promoter and induces `mucosal irritation`.                                                                                                  |

### Pathogenesis of Tobacco-Induced Injury

The cellular and molecular mechanisms driving tobacco-induced tissue injury are multifaceted:

- **Carcinogenesis and Genomic Instability:** Procarcinogens inhaled via smoke are metabolically activated by host `cytochrome P-450 (CYPs) phase I and phase II enzymes. The resulting highly reactive electrophilic intermediates bind covalently to cellular DNA, forming [[DNA adducts]]. Error-prone repair of these adducts leads to critical mutations in [[oncogenes]] and [[tumor suppressor genes]] (most notably the [[TP53 gene]] and `KRAS gene).
- **Synergistic Toxicity:** Smoking exhibits a dramatic multiplicative (synergistic) effect on cancer risk when combined with environmental or lifestyle factors such as asbestos exposure, uranium mining, and `alcohol consumption.
- **Autonomic and Cardiovascular Stress:** `Nicotine` directly causes the release of `catecholamines` from sympathetic neurons. This leads to acute physiologic stress, including [[tachycardia]], elevated [[blood pressure]], and increased myocardial oxygen demand.
- **Direct Mucosal Injury:** Reactive gases and compounds cause a direct irritant effect on the tracheobronchial mucosa, resulting in ciliary dysfunction, [[inflammation]], and excess `mucus production.

> [!warning] Diagram Alert
> Flowchart demonstrating the metabolic activation of tobacco procarcinogens by cytochrome P-450 leading to DNA adduct formation and cellular mutation

### Neoplastic Diseases (Cancers) Associated with Tobacco

Tobacco smoking is the leading exogenous cause of human cancer, accounting for approximately 90% of all `lung cancers. The risk of developing malignancy is directly proportional to the intensity and duration of exposure, typically quantified in "pack-years".

- **Respiratory Tract:** [[Squamous cell carcinoma]] and Small cell carcinoma of the lung.
- **Upper Aerodigestive Tract:** Cancers of the lip, [[oral cavity]], [[larynx]], [[pharynx]], and `esophagus.
- **Urogenital System:** `Urinary bladder carcinoma` (due to concentrated urinary excretion of `aromatic amines`), [[Renal cell carcinoma]], and Cervical carcinoma.
- **Gastrointestinal Tract:** [[Gastric adenocarcinoma]], `Pancreatic carcinoma`, [[Hepatocellular carcinoma]], and [[Colorectal carcinoma]].
- **Hematological:** Myeloid leukemia.

> **Mnemonic for Smoking-Associated Cancers:** **C-LOBES**
>
> - **C**ervix / **C**olorectal
> - **L**ung / **L**arynx / **L**eukemia (Myeloid)
> - **O**ral cavity / **O**esophagus
> - **B**ladder
> - **E**xocrine Pancreas / **E**nteric (Stomach)
> - **S**ystemic (Kidney)

### Non-Neoplastic Diseases Associated with Tobacco

Beyond oncology, the profound systemic toxicity of tobacco alters the function of nearly every major organ system:

- **Pulmonary Disorders:** It is the primary cause of `Chronic obstructive pulmonary disease (COPD), which encompasses both [[Emphysema]] and [[Chronic bronchitis]].
- **Cardiovascular Disease:** Smoking vastly accelerates the development of [[Atherosclerosis]] and `Coronary artery disease. It reduces the threshold for `ventricular fibrillation, potentiates `coronary vasospasm, and multiplies the incidence of `Myocardial infarction when combined with [[Systemic hypertension|hypertension]] and [[hypercholesterolemia]].
- **Gastrointestinal Pathology:** Smokers carry a 70% higher risk of developing [[Peptic ulcer disease]] compared to non-smokers.
- **Obstetric and Fetal Complications:** In pregnant women, `nicotine` effectively crosses the placenta and impairs fetal brain development. Maternal smoking directly contributes to `intrauterine growth restriction (lower birth weight), elevated [[perinatal mortality]], preterm birth, and `stillbirth.
- **Gynecological Effects:** Female smokers have an increased likelihood of experiencing early [[menopause]].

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
