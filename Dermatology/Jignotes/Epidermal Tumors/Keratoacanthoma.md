---
status: pending
tags: []
subject: Dermatology
topic: Epidermal Tumors
up: 255
---

# Keratoacanthoma

A keratoacanthoma is a rapidly growing, dome-shaped epidermal tumor with a central keratinous plug. Historically considered a reactive condition or pseudomalignancy, it is now widely regarded as a low-grade variant of [[squamous cell carcinoma]] that often undergoes spontaneous regression. The tumor is believed to originate from the hair follicle epithelium. 

> [!warning] Diagram Alert
> Clinical photograph showing a solitary crateriform nodule with a prominent central keratin plug on sun-exposed skin

#### Clinical Features and Natural History
The evolution of a typical keratoacanthoma is highly predictable and progresses through distinct phases:
*   **Proliferative Phase**: Begins as a small erythematous macule that rapidly evolves into a papule and then a firm, dome-shaped crateriform nodule over a period of 2 to 4 weeks.
*   **Mature Phase**: The lesion reaches a size of 2 to 3 cm and remains stable for a variable period, typically 1 to 2 months.
*   **Involution Phase**: The tumor undergoes spontaneous regression driven by terminal differentiation, expelling the central plug and leaving behind a prominent, often cosmetically disfiguring, crateriform [[Secondary Skin Lesions#Scar|scar]].

*Mnemonic for the clinical course of Keratoacanthoma:* **RSV**
*   **R**apid growth (weeks)
*   **S**table phase (months)
*   **V**anishes (involutes, leaving a scar)

#### Clinical Variants
There are four recognized types of keratoacanthoma:

| Variant | Key Characteristics |
| :--- | :--- |
| **Solitary Keratoacanthoma** | The most common form. Occurs predominantly on sun-exposed skin, particularly the central face and backs of the hands. |
| **Multiple Keratoacanthomas (Ferguson Smith type)** | An autosomal dominant familial condition (traced to Scottish kindreds) appearing in the second to third decade. Presents as crops of lesions on sun-exposed sites. Exhibits a strong tendency to develop at sites of trauma (e.g., ends of surgical excisions). |
| **Eruptive Keratoacanthomas (Grzybowski type)** | A rare, generalized eruption of hundreds to thousands of minute lesions. Spares the palms and soles but may involve the oral mucous membranes and larynx. Can cause severe pruritus, bilateral ectropion, narrowing of the oral aperture, and significant facial disfigurement. Not associated with internal malignancy. |
| **Keratoacanthoma centrifugum marginatum** | A rare variant characterized by progressive peripheral expansion with central clearing and atrophy. |

*Note on atypical locations:* A subungual keratoacanthoma can develop in the nail bed and often causes lysis of the underlying bone, which fills in after tumor excision.

#### Etiology and Predisposing Factors
The exact pathogenesis is multifactorial, with several recognized triggers:
*   **Ultraviolet radiation**: Sun-damaged skin is the primary setting for solitary lesions.
*   **Chemical carcinogens**: Exposure to photosensitizing chemicals, such as tars.
*   **Immunosuppression**: Especially noted in renal transplant recipients; in these patients, lesions should be managed aggressively as squamous cell carcinoma.
*   **Trauma**: Induction of lesions at sites of prior injury or surgical scars ([[Psoriasis|Koebner phenomenon]]).
*   **Iatrogenic**: Can erupt acutely following treatment with targeted therapies like vemurafenib or [[infliximab]]. Eruptions have also been noted within new and multi-color tattoos.

#### Histopathology
The histopathologic features of a keratoacanthoma closely resemble those of a well-differentiated squamous cell carcinoma, making differentiation challenging. 

> [!warning] Diagram Alert
> Histopathological slide showing a symmetrical, cup-shaped epidermal invagination with a central keratin-filled crater and overhanging epithelial lips

**Key Microscopic Features:**
*   **Architecture**: Symmetrical, cup-shaped or flask-shaped epithelial invagination.
*   **Central Crater**: Filled with abundant eosinophilic [[Keratinocytes|keratin]].
*   **Marginal Buttress**: A "lip" of normal or acanthotic epidermis extends over the sides of the keratin-filled crater.
*   **Cytology**: The acanthotic epithelium is composed of highly keratinized cells with pale, eosinophilic, "glassy" cytoplasm.
*   **Inflammation**: A dense inflammatory infiltrate is frequently present in the surrounding dermis, along with characteristic neutrophilic microabscesses within the tumor.
*   **Stroma**: Trapping of elastic fibers at the periphery is common.
*   **Differentiation**: Terminal differentiation is the most definitive feature; the outer border loses its infiltrative character and becomes a thin rim of keratinizing cells. *Note: The presence of true acantholysis within the tumor is incompatible with this diagnosis.*

#### Differential Diagnosis
*   **Squamous cell carcinoma**: The most critical differential. Early SCC can be clinically indistinguishable from KA. Histologically, SCC often shows deeper invasion, lack of symmetry, large nests at the base, and absence of terminal differentiation.
*   **Prurigo nodularis**: Demonstrates marked pseudoepitheliomatous hyperplasia that can mimic the architecture of KA.
*   **Warty dyskeratoma**: Presents with a central keratotic plug but histologically shows intraepidermal clefts, acantholytic cells, and pseudovilli (resembling Darier's disease), which differentiate it from KA.
*   **[[Actinic keratosis]]**: Hypertrophic variants may mimic early KA, but lack the rapid growth and classic crateriform architecture.

#### Management and Treatment
Because the biologic behavior is unpredictable and distinguishing a keratoacanthoma from an aggressive squamous cell carcinoma is often impossible, expectant management (waiting for spontaneous resolution) is generally discouraged due to the risk of severe tissue destruction.

**Surgical Therapies:**
*   **Excision**: Complete surgical excision is the treatment of choice, providing both therapeutic clearance and a complete specimen for histologic verification.
*   **[[Mohs micrographic surgery]]**: Indicated for giant lesions, anatomically sensitive areas, or to ensure clear margins if aggressive behavior is suspected.
*   **Curettage and cautery**: May be employed for smaller, typical lesions.

**Medical Therapies:**
*   **Intralesional Injections**: For classical lesions where surgery is problematic, intralesional injections of [[5-fluorouracil]] (50 mg/mL), [[Bleomycins|bleomycin]] (0.5 mg/mL), or [[methotrexate]] (25 mg/mL) placed at the base of the lesion can be highly effective. If 50% involution is not seen after 3 weeks, excision is recommended.
*   **Systemic Therapy**: Low-dose systemic methotrexate, oral Isotretinoin (such as isotretinoin or etretinate), and [[cyclophosphamide]] are utilized for multiple (Ferguson Smith) or eruptive (Grzybowski) variants to halt the appearance of new lesions and induce involution of existing ones.
*   **Radiotherapy**: Reserved for giant keratoacanthomas where surgical or electrosurgical methods are not feasible.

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
