---
status: pending
tags: []
subject: Pathology
topic: Diseases Of Wbc, Lymph Node, Spleen And Thymus
up: 477
---
# Thymus

### Normal Structure and Physiology of the Thymus

The thymus is a central lymphoepithelial organ with a starring role in [[Cell Mediated Immunity#Cell-Mediated Immunity|cell-mediated immunity]], primarily serving as the site of T lymphocyte maturation. 

*   **Embryological Origin:** Derived embryologically from the third and (inconstantly) the fourth pairs of [[pharyngeal pouches]].
*   **Weight and Development:** 
    *   At birth: Weighs 10 to 35 g.
    *   Puberty: Reaches a maximum weight of 20 to 50 g.
    *   Adulthood: Undergoes progressive involution (atrophy), shrinking to merely 5 to 15 g in older adults.
*   **Pathologic Involution:** The thymus gland may prematurely involute in children and young adults in response to severe illness, stress, or [[HIV  AIDS|HIV infection]].

> [!warning] Diagram Alert
> Anatomy and histological structure of the normal thymus gland showing the outer cortex, inner medulla, and Hassall's corpuscles

---

### Thymic Hyperplasia

Enlargement of the thymus or failure of the gland to involute normally produces [[thymic hyperplasia]].

*   **Morphology:** It is characteristically associated with the appearance of lymphoid follicles (with active germinal centers) within the medulla of the thymus, leading to the specific term **thymic follicular hyperplasia**.
*   **Clinical Associations:** Thymic hyperplasia is strongly associated with [[autoimmune diseases]]. 

**Causes of Thymic Follicular Hyperplasia:**
*   [[Myasthenia gravis]] (Most common cause)
*   [[adrenocortical hypofunction - Addison's disease|Addison's disease]]
*   [[Graves Disease|Graves' disease]]
*   [[Orthopaedics/Jignotes/Joint Disorders/Rheumatoid Arthritis]]
*   [[Systemic lupus erythematosus]] (SLE)
*   [[Scleroderma]]
*   Cirrhosis of liver

> **Mnemonic for Causes of Thymic Hyperplasia:**
> **M**y **G**reat **A**unt **R**eally **S**ees **C**learly
> *   **M**yasthenia gravis
> *   **G**raves' disease
> *   **A**ddison's disease
> *   **R**heumatoid arthritis
> *   **S**LE / **S**cleroderma
> *   **C**irrhosis of liver

---

### Thymoma

A [[thymoma]] is the most common primary tumour present in the anterosuperior mediastinum. Despite the thymus being a lymphoepithelial organ (containing both lymphocytes and epithelial cells), the term *thymoma* is strictly reserved for neoplasms derived from the thymic epithelial cells.

**Epidemiology and Clinical Features:**
*   **Age:** Predominantly affects adult patients.
*   **Presentation:**
    *   *Asymptomatic:* About 50% of cases remain silent and are discovered incidentally on routine chest X-ray or imaging.
    *   *Local Mass Effects:* Enlargement in the mediastinum can compress adjacent structures, producing a local symptom complex of cough, dyspnoea (shortness of breath), and chest pain.
    *   *Systemic/Paraneoplastic Syndromes:* Highly associated with autoimmune phenomena. The most notable association is myasthenia gravis (caused by circulating anti-acetylcholine receptor antibodies). Removal of the thymus (thymectomy) is a primary treatment modality for these patients.

**Pathological Characteristics of Thymoma:**
*   Composed of cytologically benign-appearing [[Simple diffusion|epithelial cells]] admixed with a variable number of reactive, non-neoplastic thymocytes (immature T cells).
*   Can be classified as benign (non-invasive) or malignant (invasive) based largely on macroscopic and microscopic evidence of capsular invasion into surrounding mediastinal structures, rather than cellular atypia alone.

---

### Other Tumours and Lesions of the Thymus

#### Precursor T-Cell Neoplasms
*   **Acute lymphoblastic leukemia/lymphoma (T-ALL):** These are highly aggressive neoplasms composed of immature lymphoblasts. 
*   **Clinical Presentation:** The less common T-ALL predominantly presents as a bulky thymic lymphoma (mediastinal mass) in adolescent males. It can compress the airway or major vessels, leading to respiratory distress or superior vena cava syndrome.

#### Thymic Cysts
*   Uncommon, generally benign epithelial cysts of the neck or mediastinum derived from thymic developmental remnants. They may occasionally be discovered as incidental neck masses or mediastinal masses.

---

### Differential Diagnosis of Thymic Enlargement

| Condition | Primary Cellular Component | Key Clinical Associations | Age Group Typically Affected |
| :--- | :--- | :--- | :--- |
| **Thymic follicular hyperplasia** | Reactive [[B lymphocytes]] forming follicles | Myasthenia gravis, autoimmune disorders | Variable |
| **Thymoma** | Neoplastic thymic epithelial cells | Myasthenia gravis, cough, chest pain | Adults |
| **T-ALL / Thymic lymphoma** | Malignant T lymphoblasts | Rapidly growing mass, respiratory distress | Adolescent males |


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
