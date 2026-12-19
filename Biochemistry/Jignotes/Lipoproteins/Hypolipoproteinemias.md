---
status: pending
tags: []
subject: Biochemistry
topic: Lipoproteins
up: 411
---
# Hypolipoproteinemias

### Overview of Hypolipoproteinemias

Hypolipoproteinemias are inherited metabolic disorders characterized by abnormally low levels or complete absence of specific plasma lipoproteins. These conditions disrupt normal lipid transport, leading to multisystem clinical manifestations depending on the specific genetic defect.

> [!warning] Diagram Alert
> flowchart showing the classification of hypolipoproteinemias based on the specific apolipoprotein or transport protein defect

---

### 1. Abetalipoproteinemia (Bassen-Kornzweig Syndrome)

[[Abetalipoproteinemia]] is a rare autosomal recessive disorder resulting in the complete absence of beta-lipoproteins.

*   **Biochemical Defect:** It is caused by loss-of-function mutations in the MTTP gene, which encodes the microsomal triglyceride transfer protein (MTP).
*   **Pathophysiology:** MTP is essential for transferring lipids to nascent [[chylomicrons]] in the intestine and [[Very low density Lipoprotein|VLDL]] in the liver. Due to this defect, the synthesis of lipoproteins containing apolipoprotein B (apo B-48 and apo B-100) is blocked.
*   **Lipid Profile:** Undetectable levels of chylomicrons, VLDL, and [[Low Density Lipoprotein|LDL]]. Extremely low plasma [[triglycerides]] and [[cholesterol]].
*   **Clinical Manifestations:**
    *   **Gastrointestinal:** Fat malabsorption leading to [[Epidemiology & control of acute diarrheal disease|diarrhea]], [[Bile Salts\|steatorrhea]], and failure to thrive in early childhood.
    *   **Hematological:** Presence of acanthocytes (thorny or spur-shaped red blood cells) due to abnormal red cell membrane lipid composition.
    *   **Neurological:** Severe deficiencies of fat-soluble vitamins, particularly [[Vitamin E]], lead to progressive spinocerebellar degeneration. Manifests as ataxia, loss of deep-tendon reflexes, dysmetria, and a spastic gait.
    *   **Ophthalmological:** Progressive pigmented retinopathy that can progress to blindness.
*   **Associated Vitamin Deficiencies:** Profound deficiency of Vitamin E, along with mild to moderate deficiencies of [[Vitamin A]] and [[Vitamin K]].

> **Mnemonic for Abetalipoproteinemia:** **A-B-E-T-A**
> **A**bsent LDL/VLDL/Chylomicrons
> **B**-48 and B-100 apolipoproteins missing
> **E** Vitamin severely deficient
> **T**horny red blood cells (acanthocytosis)
> **A**taxia and vision loss (retinopathy)

---

### 2. Familial Hypobetalipoproteinemia

This is an inherited condition that generally presents with a milder phenotype compared to abetalipoproteinemia.

*   **Pathophysiology:** Caused by a defect resulting in the decreased, but not totally absent, synthesis of apolipoprotein B.
*   **Lipid Profile:** Decreased levels of LDL and apolipoprotein B-100 (usually 10% to 50% of normal values).
*   **Clinical Manifestations:** Often clinically benign. Affected individuals may enjoy a healthy and long life due to a decreased risk of coronary artery disease.

---

### 3. Tangier Disease (Familial Alpha-Lipoprotein Deficiency)

[[High Density Lipoprotein\|Tangier disease]] is a rare autosomal recessive disorder characterized by the near-complete absence of [[High Density Lipoprotein|HDL]] in the plasma.

*   **Biochemical Defect:** Caused by mutations in the ABCA1 gene. The ATP-binding cassette transporter 1 (ABCA1) is responsible for the efflux of unesterified cholesterol and phospholipids from cells to apolipoprotein A-I.
*   **Pathophysiology:** In the absence of functional ABCA1, nascent HDL is poorly lipidated and rapidly cleared from the circulation. Consequently, cholesterol cannot be transported back to the liver, leading to the accumulation of cholesterol esters in phagocytic cells throughout the body. 
*   **Lipid Profile:** Extremely low or absent HDL and apolipoprotein A-I. Low serum cholesterol but elevated cellular cholesterol. Plasma triglycerides are often elevated.
*   **Clinical Manifestations:**
    *   **Pathognomonic Sign:** Markedly enlarged, grayish-yellow or orange tonsils and adenoids (due to massive cholesterol ester deposition).
    *   **Systemic:** Hepatosplenomegaly and corneal opacities.
    *   **Neurological:** Intermittent [[Inherited Peripheral Neuropathy|peripheral neuropathy]] (mononeuritis multiplex) and muscle atrophy.
    *   **Cardiovascular:** Increased risk for premature [[atherosclerosis]] and coronary artery disease due to defective reverse cholesterol transport.

---

### 4. Lecithin-Cholesterol Acyltransferase (LCAT) Deficiency

LCAT is the plasma enzyme responsible for esterifying free cholesterol within HDL particles. 

*   **Biochemical Defect:** Deficient or absent LCAT activity leads to the inability of HDL to take up and esterify cholesterol, severely impairing reverse cholesterol transport.
*   **Lipid Profile:** Very low plasma levels of HDL, elevated unesterified (free) cholesterol, elevated lecithin, and decreased cholesteryl esters. 
*   **Clinical Subtypes & Manifestations:**
    1.  *Classic LCAT Deficiency (Norum Disease):* Complete enzyme deficiency. Causes progressive corneal opacification, hemolytic anemia, and eventually [[Chronic renal failure|end-stage renal disease]] (ESRD) due to lipid deposition in the kidneys.
    2.  *Partial LCAT Deficiency (Fish-Eye Disease):* Milder variant. Presents with corneal opacities but lacks the hemolytic anemia and renal progression seen in the classic form.

---

### Comparison of Major Hypolipoproteinemias

| Feature | Abetalipoproteinemia | Familial Hypobetalipoproteinemia | Tangier Disease | LCAT Deficiency |
| :--- | :--- | :--- | :--- | :--- |
| **Defective Gene/Protein** | MTTP gene (MTP) | Apolipoprotein B | ABCA1 gene | LCAT |
| **Missing/Low Lipoproteins** | Chylomicrons, VLDL, LDL | LDL | HDL | HDL |
| **Deficient Apolipoprotein** | Apo B-48, Apo B-100 | Apo B-100 | Apo A-I | N/A (Enzyme defect) |
| **Key Clinical Findings** | Steatorrhea, acanthocytes, retinopathy, ataxia | Usually asymptomatic, low risk of CAD | Orange tonsils, hepatosplenomegaly, peripheral neuropathy | Corneal opacification, hemolytic anemia, renal failure |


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
