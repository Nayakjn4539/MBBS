---
status: pending
tags: []
subject: Pathology
topic: Breast
up: 839
---

# Squamous Metaplasia of Lactiferous Ducts

_Please note that the following detailed clinical and pathological notes are derived from external medical knowledge as this specific condition is not detailed in the provided text, and you may want to independently verify that information._

### Squamous Metaplasia of Lactiferous Ducts

**Synonyms**: Zuska disease, Periductal mastitis, Recurrent subareolar abscess.

#### 1. Definition and Overview

Squamous metaplasia of the lactiferous ducts is a benign, chronic inflammatory condition of the breast characterized by the transformation of the normal ductal epithelium into stratified squamous epithelium. This abnormal lining sheds keratin, leading to duct obstruction, rupture, and recurrent focal inflammation.

#### 2. Etiopathogenesis and Risk Factors

- **Smoking**: There is a profound association with tobacco smoking (over 90% of patients are smokers). Toxic substances in cigarette smoke are concentrated in the breast ducts and directly damage the epithelium.
- **Vitamin A Deficiency**: Smoking is thought to induce a relative, localized [[Vitamin A deficiency is related to many ocular & extra ocular manifestations|vitamin A deficiency]], which promotes squamous metaplasia in normal glandular epithelium.
- **Nipple trauma**: Occasionally, factors like a nipple piercing can act as a traumatic trigger for the metaplastic change.

#### 3. Pathophysiology

> [!warning] Diagram Alert
> flowchart showing the pathogenesis of squamous metaplasia of lactiferous ducts leading to subareolar abscess and fistula formation

1.  **Metaplasia**: The normal double-layered cuboidal/columnar lining of the subareolar ducts changes into keratinizing squamous epithelium.
2.  **Obstruction**: Sloughed keratin debris accumulates and forms a dense plug, physically blocking the lactiferous duct.
3.  **Dilatation & Rupture**: The blocked duct dilates under the pressure of accumulating secretions and keratin, eventually rupturing and spilling highly irritating keratin into the surrounding periductal stroma.
4.  **Inflammation**: A profound granulomatous inflammatory response occurs in the stroma, specifically targeting the extruded keratin.
5.  **Infection**: Secondary bacterial colonization (often by _[[Staphylococcus aureus]]_ or mixed anaerobes) leads to a frank subareolar abscess.
6.  **Fistulization**: Chronic inflammation, tissue necrosis, and recurrent abscess drainage can create a mammary duct fistula extending from the diseased duct to the skin at the edge of the areola.

#### 4. Clinical Features

- **Palpable Mass**: Patients present with a tender, erythematous, and firm subareolar mass.
- **Nipple Changes**: Due to intense periductal fibrosis and tissue scarring, patients often develop [[Nipple Disorders#Nipple Retraction|nipple retraction]] or nipple inversion. _Clinical Pearl: This presentation can closely mimic invasive [[breast carcinoma]], making biopsy and careful diagnosis essential._
- **Discharge**: A thick, pasty, cheese-like nipple discharge (composed of keratin and necrotic cellular debris) can often be expressed.
- **Fistula Formation**: Presence of a draining fistula tract at the areolar margin.
- **Recurrence**: The condition is highly recurrent if the underlying metaplastic duct is not surgically removed or if the patient continues smoking.

#### 5. Morphology (Pathology)

**Gross Features:**

- A firm, indurated fibrous mass localized immediately beneath the nipple.
- Sectioning typically reveals dilated ducts containing thick, white keratin plugs alongside small abscess cavities filled with purulent or cheesy material.

**Microscopic Features:**

- **Ductal Lining**: The hallmark feature is the replacement of normal ductal epithelium by stratified squamous epithelium, which extends abnormally deep into the lactiferous ducts.
- **Lumen**: The ductal lumens are filled with laminated, anucleate keratin flakes.
- **Stroma**:
  - Dense periductal fibrosis around the affected ducts.
  - An intense chronic inflammatory infiltrate (composed of [[lymphocytes]] and plasma cells).
  - Where ducts have ruptured, an intense foreign body giant cell reaction is seen surrounding the extravasated keratin debris.
  - [[Acute inflammation]] (abundant [[Leukocyte Classification#Neutrophils|neutrophils]]) is present if a secondary bacterial abscess has formed.

#### 6. Mnemonic for Quick Recall

**SMOKER** (to remember both the main risk factor and the clinical presentation)

- **S**quamous metaplasia (The underlying pathology)
- **M**ass in the subareolar region
- **O**pening at the areolar edge (fistula)
- **K**eratin plugs causing duct rupture
- **E**xcision of the involved duct is required for a complete cure
- **R**ecurrent abscesses (The hallmark clinical presentation)

#### 7. Treatment and Management

- **Acute Phase**: Broad-spectrum antibiotics and incision and drainage of the acute abscess.
- **Definitive Therapy**: Complete surgical excision of the involved lactiferous duct and the associated fistula tract (often referred to as Hadfield's procedure) is necessary to prevent recurrence.
- **Lifestyle Modification**: Absolute cessation of smoking is critical to long-term success.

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
