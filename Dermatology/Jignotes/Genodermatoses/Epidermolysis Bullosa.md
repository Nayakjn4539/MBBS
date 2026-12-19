---
status: pending
tags: []
subject: Dermatology
topic: Genodermatoses
up: 240
---

# Epidermolysis Bullosa

**Definition & Etiology**
*   A heterogeneous group of rare [[genetic disorders]] (also known as mechanobullous dermatoses) characterized by the formation of blisters and vesicles in response to minor physical injury, friction, or trauma.

**Classification & Pathophysiology**
The disorders are classified based on the ultrastructural level of skin cleavage and the underlying genetic defect.
> [!warning] Diagram Alert
> structural layers of the basement membrane zone showing the level of split in EB simplex, junctional EB, and dystrophic EB
*   **Epidermolysis Bullosa Simplex (EBS)**
    *   **Level of split**: Intraepidermal (within the basal cell layer due to the cytolysis of cells).
    *   **Genetic defect**: Primarily caused by mutations in genes encoding for Keratin 5 and Keratin 14 (basal forms). Suprabasal forms involve defects in transglutaminase 5, plakophilin, desmoplakin, and plakoglobin.
    *   **Inheritance**: Mostly Autosomal Dominant.
*   **Junctional Epidermolysis Bullosa (JEB)**
    *   **Level of split**: Within the lamina lucida of the basement membrane zone.
    *   **Genetic defect**: Mutations in genes encoding for Laminin 332 (LAMA3, LAMB3, LAMC2), Collagen XVII, and integrin alpha6beta4.
    *   **Inheritance**: Autosomal Recessive.
*   **Dystrophic Epidermolysis Bullosa (DEB)**
    *   **Level of split**: Sublamina densa (below the lamina densa, within the upper dermis).
    *   **Genetic defect**: Mutations in the *COL7A1* gene encoding for Type VII collagen, which results in defective or completely absent anchoring fibrils.
    *   **Inheritance**: Can be Autosomal Dominant (DDEB) or Autosomal Recessive (RDEB).

**Clinical Features**
*   **Epidermolysis Bullosa Simplex**
    *   Onset is usually at birth or during early infancy.
    *   Blisters primarily affect trauma-prone sites such as the hands, feet, knees, and elbows.
    *   Lesions typically heal *without* scarring.
    *   Symptoms are notably exacerbated during the summer months or by heat.
    *   Nails and mucosal membranes are generally normal.
*   **Junctional Epidermolysis Bullosa**
    *   *Herlitz type (Letalis form)*: Extremely severe and lethal in infancy. Presents at birth with widespread large, flaccid bullae on normal-appearing skin. It is characterized by severe oral erosions, dysplastic teeth with a cobblestone enamel, and severe laryngeal lesions or bronchial lesions that cause respiratory distress and death.
    *   *Non-Herlitz type (Benign form)*: Patients survive to adulthood. Features include generalized blister formation, marked skin atrophy, dystrophic or absent nails, and [[Alopecia Areata|alopecia]].
    *   *JEB with pyloric atresia*: Presents at birth with severe mucocutaneous fragility and gastric outlet obstruction. Associated with defects in the integrin alpha6beta4 complex.
*   **Dystrophic Epidermolysis Bullosa**
    *   *Dominant Dystrophic Epidermolysis Bullosa (DDEB)*: Blisters appear predominantly on extensor surfaces and over joints (knuckles, ankles, elbows, toes). Heals with atrophic scarring and the formation of [[milia]]. Nail thickening or dystrophy is frequent, but mucosal involvement is minimal. The *Cockayne-Touraine variant* heals with hyperkeratotic lesions, while the *Pasini variant* develops small flesh-colored papules known as albopapuloid lesions.
    *   *Recessive Dystrophic Epidermolysis Bullosa (RDEB)*: The most severe dystrophic form. Onset at birth with generalized mucocutaneous blistering. Hemorrhagic blisters heal with severe scarring, leading to digital fusion and a characteristic mitten deformity (pseudosyndactyly). Severe mucosal involvement includes esophageal strictures requiring repeated dilation, rampant dental caries, and microstomia. There is a high risk of developing aggressive [[squamous cell carcinoma]] in areas of chronic scarring (up to 50% of patients by age 35).
    *   *Bart syndrome*: A clinical variant of DDEB presenting with a mildly scarring mechanobullous dermatosis and congenital localized absence of skin.

**Diagnosis**
*   **Immunofluorescent mapping**: Determines the level of the split by staining biopsy specimens for normal components of the basement membrane zone.
    *   *Simplex*: Antigens (BP antigen, type IV collagen) are located at the blister base.
    *   *Junctional*: Bullous pemphigoid antigen is on the blister roof, while Type IV collagen is at the base.
    *   *Dystrophic*: All components are located at the blister roof.
*   **Electron microscopy**: Used to visualize the ultrastructural level of cleavage and identify specific structural deficiencies (e.g., absent anchoring fibrils).
*   **[[Molecular Diagnostics|Genetic testing]]**: Confirms the specific gene mutation (e.g., *COL7A1* for DEB).

**Treatment and Management**
*   Treatment is primarily palliative and focuses on the prevention of trauma and gentle wound care.
*   Decompression of large blisters using a sterile needle.
*   Aggressive treatment of secondary bacterial infections.
*   Nutritional support is critical, especially for patients with oral and esophageal involvement resulting in failure to thrive.
*   Aggressive dental intervention for dysplastic teeth and caries.
*   Surgical interventions: Autologous split-thickness skin grafts or cultured keratinocytes for nonhealing defects, and esophageal dilation for strictures.
*   Lifelong surveillance for the development of squamous cell carcinoma is mandatory in dystrophic variants.

**Mnemonic**
To remember the level of split and the corresponding EB type: 
*   **S**implex is **S**uperficial (Basal layer/Keratin)
*   **J**unctional is **J**ust in the middle (Lamina Lucida/Laminin)
*   **D**ystrophic is **D**eep (Sublamina densa/Collagen VII)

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
