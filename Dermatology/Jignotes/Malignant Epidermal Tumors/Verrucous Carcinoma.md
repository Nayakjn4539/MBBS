---
status: pending
tags: []
subject: Dermatology
topic: Malignant Epidermal Tumors
up: 286
---

# Verrucous Carcinoma

**Definition and Overview**
Verrucous carcinoma is a distinctive, low-grade, well-differentiated variant of [[squamous cell carcinoma]] (SCC). It is characterized by a slowly growing, fungating, warty tumor that is locally invasive but rarely, if ever, metastasizes.

**Etiology and Pathogenesis**
*   **Viral Association:** Strongly associated with [[Human Papilloma Virus|human papillomavirus]] (HPV). Pathogenesis can involve both low-risk types (e.g., HPV-6, HPV-11) and high-risk types (e.g., HPV-16, HPV-18).
*   **Non-Viral Factors:** In some cases, no HPV is detectable. Mechanical factors, such as chronic pressure, are thought to play an etiologic role.
*   **UV Radiation:** Unlike classical squamous cell carcinoma, UV light exposure is **not** considered a primary etiologic factor for verrucous carcinoma.

**Clinical Variants and Sites of Predilection**
Verrucous carcinoma is historically categorized based on its anatomical location into three main eponymic variants:

| Variant Name | Typical Anatomical Location | Key Clinical Features |
| :--- | :--- | :--- |
| **Oral florid papillomatosis** (Ackerman's tumor) | [[Oral cavity]] (tongue, gums, buccal mucosa), oropharynx, larynx, trachea | Confluent papillomatosis presenting as a white, cauliflower-like mass. |
| **Giant condyloma of Buschke-Löwenstein** | Anogenital region | Large, locally destructive, exophytic mass mimicking a giant genital wart. |
| **Carcinoma cuniculatum** | Foot (especially the plantar surface) | Slowly growing mass that resembles a recalcitrant plantar wart; can progressively invade the underlying bones. |

> [!warning] Diagram Alert
> Flowchart categorizing the 3 main clinical variants of verrucous carcinoma with their respective anatomical sites and classical presentations

**Clinical Features**
*   **Morphology:** Fungating, verrucous (warty), cauliflower-like white masses. 
*   **Growth Pattern:** Extremely slow-growing but can cause massive local destruction over many years.
*   **Invasion:** Capable of invading deep soft tissues and underlying bones if left untreated.
*   **Metastasis:** Occurs very late or not at all. Regional lymphadenopathy is usually absent or strictly reactive.

**Histopathology**
The histopathological diagnosis requires a deep and adequate biopsy, as superficial biopsies may only show benign hyperkeratosis.
*   **Architecture:** Bulbous rete ridges topped by a massive undulating keratinized mass.
*   **Tumor Margins:** The tumor exhibits a smooth, "pushing" border rather than a spiky, infiltrative invasive pattern.
*   **Basement Membrane:** The basement membrane remains intact without frank disruption.
*   **Cytology:** The squamous epithelium is highly well-differentiated. Cytologic atypia is minimal or entirely absent.
*   **Cytoplasm:** Often displays an apple-pink color with a characteristic "glassy" appearance.
*   **General Epidermal Changes:** Marked papillomatosis and acanthosis with varying (usually mild) degrees of epithelial dysplasia.

**Differential Diagnosis**
Clinically and pathologically, verrucous carcinoma must be differentiated from:
*   [[Leukoplakia]] and [[proliferative verrucous leukoplakia]]
*   [[Condyloma acuminatum]] (Genital warts)
*   Verruca vulgaris (Common warts)
*   [[Candidiasis]] (for oral lesions)
*   [[Acanthosis nigricans]] (for oral/flexural florid lesions)

**Treatment**
*   **Primary Modality:** Surgical excision with clear margins is the treatment of choice.
*   **Prognosis:** Excellent overall survival rates due to the lack of metastasis, though local recurrence and continuous spread can occur if the excision is incomplete.

**Mnemonic**
To remember the key features of Verrucous Carcinoma, use the mnemonic **"V-CANCER"**:
*   **V**errucous / cauliflower-like appearance
*   **C**uniculatum (plantar foot variant)
*   **A**ckerman's tumor (oral variant)
*   **N**o metastasis (typically)
*   **C**ondyloma of Buschke-Löwenstein (anogenital variant)
*   **E**xcision is the treatment of choice
*   **R**ete ridges are bulbous with a smooth "pushing" border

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
