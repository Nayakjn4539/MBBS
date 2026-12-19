---
status: pending
tags: []
subject: Pathology
topic: Kidney
up: 723
---

# Autosomal Recessive Polycystic Kidney Disease

> *Important Note: The provided sources only briefly classify [[polycystic kidney disease]] into adult and infantile types. Because the source material lacks detailed pathological descriptions for this specific entity, comprehensive details regarding the genetics, pathogenesis, and clinical features of Autosomal Recessive Polycystic Kidney Disease have been supplemented using external medical knowledge. You may want to independently verify this external information.*

### Autosomal Recessive Polycystic Kidney Disease (ARPKD)

#### 1. Overview and Classification
*   Autosomal recessive polycystic kidney disease (ARPKD) is a rare, genetically determined developmental disorder of the kidney.
*   It is historically referred to as the **infantile type** of polycystic kidney disease.
*   It represents one of the two main forms of polycystic kidney disease, contrasting clinically and morphologically with the more common adult type.

#### 2. Etiopathogenesis
*   **Genetics:** Inherited in an *autosomal recessive* manner. It is primarily caused by mutations in the **PKHD1 gene** (Polycystic Kidney and Hepatic Disease 1).
*   **Protein Defect:** The gene encodes a large integral membrane protein called **fibrocystin** (also known as polyductin). This protein is normally localized to the primary cilia and centrosome of renal tubular epithelial cells.
*   **Ciliopathy Mechanism:** A structural or functional defect in the cilia-centrosome complex disrupts normal mechanosensory function, leading to abnormal cell proliferation, altered fluid secretion, and characteristic cystic dilation of the collecting ducts.

#### 3. Morphologic Features
> [!warning] Diagram Alert
> Gross and microscopic appearance of the kidney in ARPKD showing radially arranged cortical cysts and a smooth external capsular surface
*   **Gross Appearance:**
    *   The kidneys are bilaterally and symmetrically enlarged.
    *   Unlike the adult form, the external capsular surface remains *smooth* because the cysts do not typically bulge through the renal capsule.
    *   The cut surface shows numerous small, cylindrical cysts arranged radially (at right angles to the capsule), extending from the medulla to the cortex. This imparts a classic sponge-like appearance to the kidney.
*   **Microscopic Appearance:**
    *   Cysts are uniform dilations lined by cuboidal epithelium.
    *   The cysts originate specifically from the collecting tubules.
    *   The normal renal parenchyma is heavily replaced or compressed by these elongated, radially arranged cysts.

#### 4. Associated Hepatic Lesions
*   A defining and obligate feature of ARPKD is its association with liver abnormalities.
*   **Congenital hepatic fibrosis:** Characterized by enlarged, fibrotic portal tracts and the proliferation of abnormally formed bile ducts (biliary dysgenesis).
*   As patients survive into later childhood, the hepatic fibrosis can progress to severe **[[portal hypertension]]**.
*   It may also be associated with cystic dilations of the intrahepatic biliary tree, known as **Caroli disease**.

#### 5. Clinical Features and Subtypes
Depending on the age of presentation, ARPKD is clinically subdivided into perinatal, neonatal, infantile, and juvenile forms.
*   **Perinatal/Neonatal Form:**
    *   Most common and severe presentation.
    *   Presents with massive, bilateral flank masses at birth.
    *   Decreased fetal urine production leads to **[[oligohydramnios]]** (reduced [[amniotic fluid]]).
    *   **[[Agenesis of Kidneys#Potter Sequence|Potter sequence]]:** The lack of amniotic fluid causes fetal compression, resulting in altered facies (low-set ears, flattened nose, micrognathia), positional limb deformities (clubfoot), and severe **pulmonary hypoplasia**.
    *   Most neonatal deaths are attributed to respiratory failure from pulmonary hypoplasia, rather than [[Acute renal failure|renal failure]].
*   **Infantile/Juvenile Form:**
    *   Patients who survive the neonatal period often develop [[chronic renal failure]] and treatment-resistant systemic [[Systemic hypertension|hypertension]].
    *   Hepatic manifestations, such as splenomegaly and variceal bleeding due to portal hypertension, become prominent as the child ages.

#### 6. Comparison of Polycystic Kidney Diseases

| Feature | Autosomal Recessive (Infantile) PKD | Autosomal Dominant (Adult) PKD |
| :--- | :--- | :--- |
| **Inheritance** | Autosomal recessive | Autosomal dominant |
| **Gene Mutation** | PKHD1 gene | PKD1 gene or PKD2 gene |
| **Onset** | Infancy / Childhood | Adulthood |
| **Cyst Origin** | Collecting ducts | Any part of the [[nephron]] |
| **Gross Appearance** | Enlarged, smooth surface, radial cysts | Massively enlarged, nodular/bumpy surface |
| **Associated Lesions** | Congenital hepatic fibrosis | Berry aneurysms, [[mitral valve prolapse]], hepatic cysts |

#### 7. Helpful Mnemonic
To remember the key characteristics of ARPKD, use the mnemonic **CHILD**:
*   **C** - **C**ollecting duct cysts
*   **H** - **H**epatic fibrosis (Congenital)
*   **I** - **I**nfantile onset
*   **L** - **L**ung hypoplasia (due to oligohydramnios)
*   **D** - **D**eath often perinatal (secondary to respiratory failure)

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
