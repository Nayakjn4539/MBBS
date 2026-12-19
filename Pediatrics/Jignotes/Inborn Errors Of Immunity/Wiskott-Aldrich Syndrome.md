---
status: pending
tags: []
subject: Pediatrics
topic: Inborn Errors Of Immunity
up: 473
---

# Wiskott-Aldrich Syndrome

### Wiskott-Aldrich Syndrome (WAS)

**Aetiology and Genetics**
*   **Inheritance Pattern:** It is a rare X-linked recessive disorder that occurs almost exclusively in males.
*   **Genetic Mutation:** Caused by mutations on the [[Abnormal sex chromosome Constitutions|X chromosome]] at the Xp11.22–23 locus. 
*   **Pathogenic Defect:** The mutated gene encodes for the Wiskott-Aldrich syndrome protein (WASP), which is predominantly expressed in the cytoplasm of [[lymphocytes]] and [[platelets]]. WASP is critical for the normal development and regulation of the actin cytoskeleton and plays an important role in [[apoptosis]]. 

**Pathophysiology**
The absence or dysfunction of WASP leads to a combined [[Acquired Immunodeficiency Syndrome|immunodeficiency]] involving both humoral and cellular immune mechanisms. 
*   **Humoral Defect:** Patients exhibit an inability to produce adequate antibodies against specific antigens, particularly polysaccharide antigens. There is typically an absence or marked reduction in isoagglutinins.
*   **Cellular Defect:** Characterized by progressive [[lymphopenia]] and defective T-cell signaling. 
*   **Hematological Defect:** Platelets are produced abnormally; they are smaller than normal (microthrombocytopenia) and display impaired functional capabilities, resulting in a significantly heightened bleeding tendency out of proportion to the isolated platelet count.

> [!warning] Diagram Alert
> Flowchart detailing the pathogenesis of Wiskott-Aldrich Syndrome starting from the WAS gene mutation, leading to cytoskeletal defects, and branching into the distinct hematological and immunological downstream effects

**Clinical Features**
The clinical phenotype can vary from a fulminant course to a milder variant predominantly featuring bleeding (often referred to as X-linked thrombocytopenia). Symptoms generally present in the neonatal period or early infancy. 

> **Mnemonic:** **WATER**
> **W**iskott-**A**ldrich
> **T**hrombocytopenia
> **E**czema
> **R**ecurrent infections

| Clinical Manifestation | Description & Details |
| :--- | :--- |
| **Bleeding Diathesis** | Often the earliest presenting sign in neonates. Presents as petechiae, [[Hemorrhagic Disorders\|purpura]], oozing from mucous membranes, and bloody diarrhoea. |
| **Immunodeficiency** | High susceptibility to recurrent bacterial infections ([[otitis media]], [[pneumonia]], meningitis, and septicaemia), particularly caused by encapsulated organisms like *Streptococcus pneumoniae*, *Neisseria meningitidis*, and *Haemophilus influenzae*. Patients also suffer from severe viral infections (recurrent [[HSV Infection\|herpes simplex]], severe varicella, [[molluscum contagiosum]]) and opportunistic fungal infections (e.g., *Candida*, *Pneumocystis jirovecii*). |
| **Dermatological** | Classic atopic eczema that is often severe and difficult to manage. Other atopic symptoms such as food allergy and [[asthma]] may also develop later. |
| **Systemic** | Severe [[failure to thrive]] is commonly observed in untreated infants. |

**Complications**
*   **Malignancy:** A markedly increased long-term risk of developing lymphoreticular malignancies, particularly [[Epstein-Barr virus]] (EBV)-driven B cell lymphoma and myeloid leukaemia.
*   **Autoimmunity:** The dysregulated immune system frequently leads to associated autoimmune disorders. 

**Diagnosis and Investigations**
A diagnosis of WAS should be highly suspected in any male infant presenting with congenital or early-onset microthrombocytopenia.
*   **Complete Blood Count (CBC):** Reveals isolated [[Drug Induced Thrombocytopenia|thrombocytopenia]] accompanied by a characteristically reduced platelet size (low mean platelet volume).
*   **Immunological Workup:** Demonstrates low or absent specific antibody responses to polysaccharide antigens (like the pneumococcal vaccine). Immunoglobulin assays may show low or normal IgG, decreased IgM, and elevated IgA and IgE levels.
*   **Flow Cytometry:** Evaluates WASP expression; a reduction or total absence of the Wiskott-Aldrich syndrome protein in peripheral blood lymphocytes is highly indicative of the disease.
*   **Genetic Testing:** Definitive confirmation is achieved by DNA analysis to identify the pathogenic mutation in the WAS gene.

**Management**
*   **Curative Treatments:**
    *   **[[Hematopoietic Growth Factors|Hematopoietic stem cell transplantation]] (HSCT):** This is the definitive and curative treatment of choice, ideally performed in early infancy before irreversible organ damage or severe infections occur.
    *   **[[Gene therapy and application of genetics in medicine|Gene therapy]]:** Has been successfully employed as a viable alternative for patients who lack a suitably matched bone marrow donor.
*   **Supportive and Prophylactic Care:**
    *   **[[Immunoglobulins|Intravenous immunoglobulin]] (IVIg) or Subcutaneous immunoglobulin (SCIg):** Administered to replace deficient antibodies and decrease the frequency of infections.
    *   **Antimicrobial Prophylaxis:** Routine use of broad-spectrum antibiotics (e.g., [[cotrimoxazole]]) to prevent life-threatening infections.
    *   **Transfusions:** Platelet transfusions and blood transfusions may be required during acute or life-threatening haemorrhagic episodes.
    *   **[[Splenectomy]]:** May be considered to improve platelet counts and alleviate bleeding risks; however, this must be approached with extreme caution as it further increases the already high risk of overwhelming bacterial sepsis in these immunocompromised patients.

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
