---
status: pending
tags: []
subject: Pathology
topic: Environmental And Nutritional Diseases
up: 328
---

# Sever Acute Malnutrition

### Severe Acute Malnutrition (SAM) / Protein Energy Malnutrition (PEM)

[[Severe Acute Malnutrition]] (SAM), also widely recognized as [[Integrated Child Development Services|Protein Energy Malnutrition]] (PEM), is a critical condition arising from an inadequate consumption of proteins and/or calories. It is a major cause of childhood morbidity and mortality in low-income countries. 

Malnutrition can be broadly classified into:
*   **Primary Malnutrition:** Arises directly from a diet deficient in essential nutrients (e.g., starvation, inadequate food supply). 
*   **Secondary Malnutrition:** Occurs as a consequence of chronic illnesses that impair nutrient absorption, increase metabolic demand, or cause excessive loss of nutrients (e.g., cachexia in advanced [[Molecualr Basis of Cancer|cancer]], chronic infections, malabsorption syndromes).

The two main primary forms of SAM syndromes in children are **[[Marasmus]]** and **[[Kwashiorkor]]**.

---

### Marasmus

Marasmus is the childhood form of starvation that develops when the diet is severely lacking in overall calories (both proteins and non-proteins). 

**Pathogenesis:**
*   **Energy Deficit:** The profound lack of overall calories triggers the body to utilize its own structural compartments for energy.
*   **Somatic Protein Depletion:** The somatic protein compartment (mainly skeletal muscle) is rapidly catabolized to provide amino acids as a source of energy.
*   **Fat Mobilization:** Subcutaneous fat is broken down to provide fatty acids as fuel.
*   **Visceral Sparing:** The visceral protein compartment (e.g., liver proteins) is remarkably preserved. Consequently, [[Albumin|serum albumin]] levels remain normal or are only slightly reduced.

**Clinical and Morphological Features:**
*   **Severe Weight Loss:** The child’s weight falls to less than 60% of normal for their sex, height, and age.
*   **Emaciation:** Extreme muscle wasting and loss of subcutaneous fat give the extremities an emaciated appearance.
*   **Monkey-like Face:** The head appears disproportionately large for the wasted body, and the loss of buccal fat pads creates a characteristic "old person" or "monkey-like" face.
*   **Absence of Edema:** Because serum albumin is maintained, there is no generalized edema.
*   **Skin and Hair:** The skin is lax and dry. Hair becomes thin and dry.
*   **Immune Deficiency:** Patients exhibit impaired T-cell-mediated immunity, making them highly susceptible to concurrent infections and frequent [[Epidemiology & control of acute diarrheal disease|diarrhea]].

---

### Kwashiorkor

Kwashiorkor occurs when the dietary intake is severely deficient in proteins but has a relatively adequate, or even high, carbohydrate (caloric) intake. It is classically seen in children who are weaned off breast milk onto a purely carbohydrate-based diet (e.g., rice or cassava gruel).

**Pathogenesis:**
*   **Protein Deficit:** The severe protein deprivation primarily affects the visceral protein compartment.
*   **Hypoalbuminemia:** Decreased hepatic synthesis of proteins leads to severe [[Plasma Proteins|hypoalbuminemia]], which lowers the plasma oncotic pressure, resulting in the extravasation of fluid into the interstitial space.
*   **Liver Dysfunction:** The lack of [[apolipoproteins]] prevents the packaging and export of triglycerides from the liver, leading to lipid accumulation within [[Bilirubin Metabolism|hepatocytes]].

**Clinical and Morphological Features:**
*   **Edema:** Generalized edema (anasarca) is the hallmark sign, masking the underlying weight loss.
*   **Fatty Liver:** Hepatomegaly due to a massive [[fatty liver]] (steatosis) is a defining feature.
*   **Skin Changes:** Characteristic "flaky paint appearance" consisting of alternating zones of hyperpigmentation and hypopigmentation with desquamation.
*   **Hair Changes:** Loss of hair color alternating with bands of normal pigmentation reflecting periods of adequate and inadequate protein intake, known as the **flag sign**.
*   **Body Composition:** Subcutaneous fat and muscle mass are relatively spared compared to Marasmus.
*   **Apathy and Anorexia:** Children are characteristically lethargic, apathetic, and lack appetite.

> [!warning] Diagram Alert
> Flowchart illustrating the pathogenesis of Marasmus vs Kwashiorkor, showing the differential depletion of the somatic protein compartment versus the visceral protein compartment

---

### Differences Between Kwashiorkor and Marasmus

| Feature | Kwashiorkor | Marasmus |
| :--- | :--- | :--- |
| **Dietary Defect** | Severe protein deficiency with adequate calories | Severe deficiency of overall calories (both protein and energy) |
| **Age of Onset** | Usually > 1 year (after weaning) | Usually < 1 year (infancy) |
| **Weight Loss** | Present but masked by edema (60-80% of normal) | Severe (< 60% of normal) |
| **Edema** | Present (due to severe hypoalbuminemia) | Absent |
| **Skeletal Muscle** | Relatively spared | Severely catabolized (marked muscle wasting) |
| **Subcutaneous Fat** | Spared | Completely mobilized / absent |
| **Liver** | Enlarged fatty liver (hepatomegaly) | No fatty liver |
| **Skin Lesions** | Flaky paint appearance | Dry, wrinkled skin |
| **Hair Changes** | Present (flag sign) | Thin, dry hair (no flag sign) |
| **Mental Status** | Apathetic, irritable, anorexic | Alert, voracious appetite |
| **Serum Albumin** | Markedly decreased | Normal or slightly decreased |

---

### Memory Aids / Mnemonics

**Mnemonic for MARASMUS:** **"M-A-R-A-S-M-U-S"**
*   **M**uscle wasting severe
*   **A**bsence of edema
*   **R**educed weight (<60%)
*   **A**lert and hungry
*   **S**ubcutaneous fat loss
*   **M**onkey-like face
*   **U**nrelenting overall calorie starvation
*   **S**omatic protein compartment depleted

**Mnemonic for KWASHIORKOR:** **"F-L-A-K-E"**
*   **F**atty liver & **F**lag sign (hair)
*   **L**ethargic/Apathetic
*   **A**lbumin low (Visceral protein depletion)
*   **K**alories are adequate (protein is the primary deficit)
*   **E**dema (generalized) & **E**nlarged liver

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
