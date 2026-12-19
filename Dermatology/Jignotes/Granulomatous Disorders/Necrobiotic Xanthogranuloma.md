---
status: pending
tags: []
subject: Dermatology
topic: Granulomatous Disorders
up: 301
---

# Necrobiotic Xanthogranuloma

### Necrobiotic Xanthogranuloma (NXG)

Necrobiotic xanthogranuloma (NXG) is an uncommon, gradually progressive multisystem disease with prominent cutaneous findings and an unknown etiology. It is classified within the spectrum of adult orbital xanthogranulomatous disease (AOXGD), which also includes adult-onset xanthogranuloma (AOX) and adult-onset asthma with periocular xanthogranuloma (AAPOX). 

#### Epidemiology
*   **Age of onset:** Mean age is approximately 50 years, with a broad range from 25 to 80 years or older.
*   **Gender:** Affects men and women equally.

> [!warning] Diagram Alert
> Clinical presentation of periorbital yellow plaques and ulcerated orange-red trunk plaques in Necrobiotic Xanthogranuloma

#### Clinical Features
**Cutaneous Manifestations**
*   **Primary Lesions:** Deep, firm, and indurated yellow (xanthomatous) plaques and nodules.
*   **Location:** 
    *   **Periorbital area:** The most commonly affected site, occurring in >80% of patients. Can extend deeply into the orbit and may be clinically mistaken for xanthelasma.
    *   **Trunk and proximal extremities:** Typically present as orange-red plaques with an active red border and an atrophic center showcasing superficial telangiectasias. These can grow very large, up to 25 cm in diameter.
    *   **Acral sites:** Nodules may occur, and in some cases, they are strictly limited to the subcutaneous tissue.
*   **Evolution:** Multicentric involvement is typical. Lesions may initially present in scars, and ulceration occurs in approximately 50% of cases, leading to extensive atrophic scarring.

**Extracutaneous Manifestations**
*   **Ophthalmologic:** Eye involvement is highly characteristic. Patients complain of burning, itching, or pain. Clinical complications include [[diplopia]], [[conjunctivitis]], [[keratitis]], [[scleritis]], [[Anterior Uveitis|uveitis]], iritis, ectropion, and [[proptosis]]. Progressive scarring, ulceration, and anatomical distortion can lead to visual occlusion and eventually blindness.
*   **Systemic:** Other organ involvement may include lymphadenopathy, [[Chronic Liver Disease|hepatosplenomegaly]], and lesions within the mucosal, myocardial, and pulmonary systems. 

#### Hematological and Systemic Associations
A profound link exists between NXG and hematological dyscrasias, necessitating extensive diagnostic workups:
*   **Paraproteinemia:** Approximately 80% of cases exhibit a monoclonal IgG paraproteinemia (usually kappa light chain); an IgA paraproteinemia occurs rarely. 
*   **Bone Marrow Abnormalities:** Manifestations can range from [[leukopenia]], [[Definition and Classification of Anemia|anemia]], and [[Pulmonary Eosinophilia|eosinophilia]] to marrow plasmacytosis (25–50% of patients) and frank [[multiple myeloma]] (10–20% of patients).
*   **Malignancy Risk:** Patients are at risk for developing a [[myelodysplastic syndrome]], [[chronic lymphocytic leukemia]], [[Hodgkin lymphoma]], or [[non-Hodgkin lymphoma]].
*   **Timeline:** The cutaneous manifestations of NXG classically predate the onset of myeloma or myelodysplastic syndromes by an average of 2.5 years, though this gap can extend up to 20 years.

#### Histopathology
The pathologic landscape of NXG is distinct and deep, involving both the dermis and subcutis:
*   **Collagen:** Extensive zones of degenerated [[Alveolar-Capillary Membrane|collagen]] surrounded by palisaded [[macrophages]].
*   **Cellular Infiltrate:** Macrophages appear in diverse forms, including foamy cells, Touton giant cells, epithelioid cells, and massive giant cells (sometimes containing >50 nuclei).
*   **Distinctive Markers:** Atypical multinucleated giant cells displaying polarized nuclei (nuclei clustered at one end) are visualized in >80% of cases.
*   **Depth:** The granulomatous process aggressively extends into the subcutaneous fat, leading to the obliteration of fat lobules.
*   **Lipid Deposits:** Cholesterol clefts and extracellular lipid deposits are highly prominent (though not universally present). 
*   **Inflammation:** A perivascular and interstitial infiltrate comprising lymphocytes and plasma cells is characteristic, alongside the presence of polytypic lymphoid follicles.
*   **Pathogenesis Note:** The concurrent monoclonal gammopathy of undetermined significance (MGUS) is believed to mechanistically drive the enhanced intracellular accumulation of cholesterol within the histiocytes.

> [!warning] Diagram Alert
> Histological comparison between Necrobiotic Xanthogranuloma and Necrobiosis Lipoidica detailing cellular infiltrates, Touton giant cells, and architectural changes

#### Differential Diagnosis (Histological)
NXG must primarily be distinguished from [[necrobiosis lipoidica]] and other histiocytic disorders. 

| Histological Feature | Necrobiotic Xanthogranuloma | Necrobiosis Lipoidica |
| :--- | :--- | :--- |
| **Giant Cells** | Highly atypical, frequent Touton giant cells, polarized nuclei (>80%) | Fewer atypical giant cells, typical foreign-body type |
| **Lymphoid Tissue** | Prominent lymphoid follicles (polytypic) | Generally absent or far less prominent |
| **Lipid Accumulation** | Prominent cholesterol clefts and extracellular lipid | Less prominent |

#### Treatment
The progressive, destructive nature of NXG demands aggressive therapeutic management. Based on literature case reports and series, treatment interventions successfully deployed include:
*   **Immunomodulatory & Targeted Therapy:** [[Thalidomide]] and [[dexamethasone]] combination.
*   **Biologic/Infusion Therapy:** [[Immunoglobulins|Intravenous immunoglobulin]] (IVIG).
*   **Chemotherapy:**
    *   [[Chlorambucil]].
    *   2-chlorodeoxyadenosine (Cladribine).
    *   [[Cyclophosphamide]]-dexamethasone pulsed therapy (particularly indicated for recalcitrant cases with paraproteinemia and ocular involvement).
*   **Procedural:** Extracorporeal photopheresis.

> **Mnemonic for Necrobiotic Xanthogranuloma: "NXG"**
> *   **N** = **N**ecrobiotic collagen, **N**odules (yellow-orange), **N**eoplasm risk (multiple myeloma, lymphoma).
> *   **X** = **X**anthomatous plaques, **X**tra-cutaneous involvement (especially eye complications like proptosis, scleritis).
> *   **G** = **G**iant cells (Touton and polarized nuclei), **G**ammopathy (Monoclonal IgG paraproteinemia).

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
