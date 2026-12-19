---
status: pending
tags: []
subject: Pathology
topic: Environmental And Nutritional Diseases
up: 319
---

# Effects of Alcohol

### Metabolism of Alcohol

[[Effects of Alcohol|Ethanol]] absorption begins in the stomach and small intestine and is rapidly distributed to different organs. The primary site of alcohol metabolism is the liver. Ethanol is oxidized to a toxic intermediate, acetaldehyde, which is then further metabolized to acetate. 

> [!warning] Diagram Alert
> Flowchart showing the metabolism of ethanol in the hepatocyte via ADH, MEOS, and Catalase pathways, culminating in the production of acetate in the mitochondria

The metabolism occurs via three distinct enzyme systems:
1. **Alcohol dehydrogenase (ADH):** Located in the [[cytosol]]; handles the majority of alcohol oxidation.
2. **Microsomal ethanol oxidation system (MEOS):** Involves the cytochrome P-450 system (specifically the CYP2E1 isoform) located in the [[endoplasmic reticulum]].
3. **[[Catalase]]:** Located in the [[peroxisomes]]; serves as a minor metabolic pathway, accounting for roughly 5% of ethanol metabolism.

Following oxidation, acetaldehyde enters the [[mitochondria]] where it is converted to acetic acid (acetate) by the enzyme aldehyde dehydrogenase (ALDH).

### Acute Effects of Alcohol Toxicity

Acute alcohol intake exerts its depressant and toxic effects predominantly on the [[Central Nervous System]] (CNS) but can also induce acute injury to the liver and gastric mucosa.

| Organ System | Acute Manifestations |
| :--- | :--- |
| **Central Nervous System** | Causes drowsiness at blood levels of ~200 mg/dL; progresses to disordered cortical, motor, and intellectual behavior, followed by profound CNS depression, stupor, and [[coma]] at higher levels. |
| **Liver** | May induce acute alcoholic hepatitis manifesting with fever, right hypochondrial tenderness, and [[jaundice]]. |
| **[[Right-Sided Heart Failure#Gastrointestinal Tract\|Gastrointestinal Tract]]** | Can induce [[acute gastritis]] and gastric ulceration leading to massive bleeding. |

### Chronic Effects of Alcohol Toxicity

Chronic alcoholism produces diverse, multi-organ systemic effects and leads to severe morbidity and mortality.

#### Hepatic Effects: [[Alcoholic Liver Disease]]
Chronic alcohol consumption produces a spectrum of progressive liver injuries:
*   **Hepatic steatosis ([[Fatty liver]]):** The earliest manifestation. Characterized by the accumulation of multiple lipid droplets in the cytoplasm of [[Bilirubin Metabolism|hepatocytes]].
*   **Alcoholic hepatitis:** Characterized by ballooning degeneration and hepatocellular necrosis. Hepatocytes may contain Mallory bodies (or alcoholic hyalin), which are eosinophilic intracytoplasmic inclusions composed of cytoskeletal [[intermediate filaments]]. Accompanied by a prominent neutrophilic inflammatory infiltrate and pericellular fibrosis (yielding a chicken-wire appearance).
*   **Alcoholic cirrhosis:** Irreversible end-stage liver disease. Classically begins as micronodular cirrhosis (nodules < 3mm) in a large, fatty liver, which over years shrinks into a non-fatty macronodular cirrhosis causing a characteristic hobnail liver. Leads to severe [[portal hypertension]].

#### Central Nervous System Effects
*   **Wernicke-Korsakoff syndrome:** A severe neurological condition caused by alcohol-induced [[Vitamin B1|thiamine deficiency]] (Vitamin B1). It presents initially as Wernicke's encephalopathy (confusion, ataxia, ophthalmoplegia) and can persist as Korsakoff's psychosis.
*   **Other Neurological sequelae:** Patients may develop progressive cerebral atrophy, cerebellar degeneration, and optic neuropathy.

#### Cardiovascular Effects
*   **Alcoholic cardiomyopathy:** Direct myocardial toxicity leads to a dilated congestive cardiomyopathy, characterized by ventricular dilation and poor contractile function.
*   **[[Cardiovascular Diseases|Hypertension]]:** High blood alcohol levels cause a vasopressor effect triggered by the release of [[catecholamines]].
*   **[[Cardiac arrhythmias]]:** Alcoholics are highly susceptible to sudden, fatal arrhythmias.
*   **Coronary Artery Disease:** While light "social drinking" may increase [[high-density lipoproteins]] (HDL) and protect against CAD, heavy chronic consumption dramatically decreases HDL levels, promoting atherosclerosis.

#### Gastrointestinal and Pancreatic Effects
*   **Gastrointestinal haemorrhage:** Massive bleeding can occur from [[gastritis]], [[peptic ulcers]], or ruptured [[esophageal varices]] (secondary to portal hypertension).
*   **[[Acute Pancreatitis|Pancreatitis]]:** Heavy alcohol intake is a leading cause of both acute pancreatitis and [[chronic pancreatitis]].

#### Carcinogenic Effects
Ethanol itself is not a direct-acting carcinogen, but chronic consumption is a major risk factor for several malignancies:
*   **Mechanism:** Acetaldehyde acts as a potent tumor promoter. Furthermore, ethanol inhibits the normal detoxification of environmental chemical carcinogens (such as nitrosamines). 
*   **Associated Cancers:** Greatly increases the risk of developing oral cavity cancer, pharyngeal cancer, [[laryngeal cancer]], [[Alcohol - Acute and Chronic|esophageal cancer]], and [[hepatocellular carcinoma]].
*   The carcinogenic risk is multiplicatively amplified when alcohol is combined with smoking.

#### Nutritional Effects
*   **[[Integrated Child Development Services|Malnutrition]]:** Ethanol provides substantial "empty calories" replacing normal nutrient intake.
*   Causes profound deficiencies of [[vitamins]] (most notably [[Vitamin B1\|thiamine]] and [[Folate|folate]]) and trace elements.

---

**Mnemonic for the Systemic Effects of Chronic Alcoholism:**
**"ALCOHOLIC"**
*   **A**naemia / **A**rrhythmias
*   **L**iver disease (Steatosis, Hepatitis, [[Chronic Liver Disease|Cirrhosis]])
*   **C**NS disorders (Wernicke-Korsakoff syndrome, cerebral atrophy)
*   **O**ncogenesis (Hepatocellular carcinoma, esophageal cancer)
*   **H**ypertension / **H**eart failure ([[dilated cardiomyopathy]])
*   **O**ptic neuropathy
*   **L**ipids altered (Decreased [[High Density Lipoprotein|HDL]])
*   **I**ntestinal varices (portal hypertension)
*   **C**hronic and acute pancreatitis

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
