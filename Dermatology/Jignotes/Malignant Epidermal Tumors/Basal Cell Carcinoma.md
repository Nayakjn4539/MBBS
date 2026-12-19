---
status: pending
tags: []
subject: Dermatology
topic: Malignant Epidermal Tumors
up: 283
---

# Basal Cell Carcinoma

### Basal Cell Carcinoma (BCC)

**Basal cell carcinoma** (BCC) is a neoplasm of the epidermal basal cells and represents the most common malignant epidermal tumor. It is a locally invasive malignancy that rarely metastasizes.

#### Etiology and Pathogenesis
*   **Risk Factors:** Prolonged exposure to ultraviolet rays (sunlight), fair skin, previous [[radiation therapy]], burn scars, and genetic predispositions such as [[xeroderma pigmentosum]] and [[nevoid basal cell carcinoma syndrome]] (also known as Gorlin syndrome) strongly predispose individuals to BCC.
*   **Molecular Pathway:** Activation of the Sonic hedgehog pathway is heavily implicated in the development of BCC.

#### Clinical Subtypes

##### 1. Nodular Basal Cell Carcinoma (Classic BCC)
*   **Prevalence & Sites:** Constitutes 50% to 80% of all BCCs. It predominantly occurs on the face (85-90% on the head and neck), with the nose being the most favored site (25-30%), followed by the forehead, ears, periocular areas, and cheeks.
*   **Morphology:** Begins as a small, painless, waxy, and semi-translucent or pearly nodule. 
*   **Key Features:** It typically forms around a central depression that may ulcerate, crust, and bleed easily upon slight injury. The edges of larger lesions characteristically develop a raised, everted, pearly border. Small telangiectases (dilated blood vessels) commonly course through the surface of the lesion.
*   **[[Basal Cell Carcinoma|Rodent Ulcer]]:** A neglected, advanced noduloulcerative BCC that deeply invades and destroys underlying tissues (gnawing into it like a rodent).

##### 2. Cystic Basal Cell Carcinoma
*   **Morphology:** Presents as dome-shaped, blue-gray cystic nodules. 
*   **Differential:** Clinically, this variant closely mimics benign adnexal tumors such as eccrine hidrocystomas and apocrine hidrocystomas.

##### 3. Morpheic Basal Cell Carcinoma (Morpheaform or Cicatricial BCC)
*   **Prevalence & Sites:** Accounts for 2% to 6% of all BCCs, with 95% occurring on the head and neck.
*   **Morphology:** Presents as a yellow or white, waxy, sclerotic plaque or ill-defined nodule that deceptively resembles a scar.
*   **Key Features:** The classic pearly rolled border and ulceration are variably present, and ulceration is usually a late occurrence. Because it lacks typical BCC features, it is often missed or misdiagnosed for long periods. 
*   **Behavior:** Classified as a high-risk BCC due to its aggressive local invasive behavior, subclinical extension, and high tendency to recur.

##### Other Variants
*   **Superficial Basal Cell Carcinoma:** Flat, dry, psoriasiform, scaly plaques with a threadlike raised border, frequently seen on the trunk and limbs.
*   **Pigmented Basal Cell Carcinoma:** Has the morphological features of a nodular BCC but contains brown or black pigmentation, commonly seen in dark-complexioned individuals (such as Latin Americans, Hispanics, and Asians).

---
**Mnemonic for Classic Nodular BCC signs:**
**PEARL**
**P** - Pearly border
**E** - Erythema / Easily bleeds
**A** - Arborizing vessels (telangiectasia)
**R** - Rolled edge
**L** - Locally invasive
---

#### Histopathology
The clinical behavior of the BCC correlates closely with its histologic subtype. 
*   **General Features:** Early lesions display small, dark-staining polyhedral cells resembling the basal cell layer of the epidermis, featuring large nuclei and small nucleoli.
*   **Tumor Architecture:** Tumor cells arrange in regular, compact columns or nests. A hallmark feature is peripheral palisading, where the outermost cells of the tumor nests align vertically like a fence.
*   **Stroma:** The dermal stroma is an integral part of the tumor, appearing loose and fibromyxoid, frequently highlighted by metachromatic toluidine blue staining. Retraction artifact (a clear cleft between the tumor nests and the surrounding stroma) is commonly observed.
*   **Morpheaform Specifics:** Distinctive strands of basal cells are interspersed amid densely packed, hypocellular connective tissue.

> [!warning] Diagram Alert
> Histopathological slide of Basal Cell Carcinoma highlighting nests of basaloid cells with peripheral palisading, set within a fibromyxoid stroma with retraction clefts

#### Differential Diagnosis

| BCC Subtype | Principal Differential Diagnoses |
| :--- | :--- |
| **Nodular BCC** | [[Sebaceous hyperplasia]], [[squamous cell carcinoma]], amelanotic melanoma, pyogenic granuloma. |
| **Cystic BCC** | Eccrine hidrocystoma, apocrine hidrocystoma. |
| **Morpheaform BCC** | Desmoplastic trichoepithelioma, [[microcystic adnexal carcinoma]], [[desmoplastic melanoma]], localized [[Secondary Skin Lesions#Scar\|scar]]. |
| **Pigmented BCC** | [[Malignant melanoma]], pigmented nevus, [[seborrheic keratosis]]. |
| **Superficial BCC** | [[Psoriasis]], [[nummular eczema]], Bowen's disease. |

#### Management
The primary goal is complete eradication to prevent local tissue destruction.
*   **Surgical excision:** The mainstay of treatment for standard BCCs, offering a high cure rate.
*   **[[Mohs micrographic surgery]]:** The treatment of choice for recurrent BCCs, tumors with aggressive histology (e.g., morpheic basal cell carcinoma, infiltrative basal cell carcinoma), tumors with poorly defined clinical margins, and lesions located in high-risk or cosmetically sensitive areas (H-zone of the face).
*   **Curettage and electrodesiccation:** Used for superficial or well-defined small nodular tumors, but contraindicated in high-risk histologic subtypes like morpheaform BCC.
*   **Targeted Therapy:** For advanced, locally destructive, or metastatic BCCs, Sonic hedgehog pathway inhibitors such as vismodegib and sonidegib are utilized.
*   **Radiation therapy:** Used in elderly patients who are poor surgical candidates or for tissue preservation in critical areas (e.g., eyelids).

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
