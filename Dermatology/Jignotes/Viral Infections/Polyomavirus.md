---
status: pending
tags: []
subject: Dermatology
topic: Viral Infections
up: 85
---

# Polyomavirus

### Trichodysplasia Spinulosa (Viral-Associated Trichodysplasia)

**Trichodysplasia spinulosa** is a rare cutaneous viral infection that presents primarily with distinctive spiny facial lesions. It is directly linked to an underlying state of severe immune compromise. 

#### Etiology and Pathogenesis
*   **Pathogen:** The disease is caused by the **Trichodysplasia spinulosa-associated polyomavirus** (TSPyV), a specific polyomavirus.
*   **Host Status:** It occurs almost exclusively in **immunosuppressed patients**.
    *   Frequently seen in patients with **lymphoreticular malignancies**.
    *   Common in **organ transplant recipients** undergoing intense **immunosuppressive regimens**.

#### Clinical Features
*   **Primary Lesions:** Eruption of multiple **erythematous papules** measuring 1–3 mm in size.
*   **Hallmark Sign:** Papules frequently display a central, **keratotic white excrescence** (producing a "spiny" appearance due to follicular distention).
*   **Distribution:** 
    *   Predominantly affects the face, localizing severely to the **midface**, **glabella**, and **chin**.
    *   Lesions are often extremely numerous and may reach confluence.
*   **Complications & Associated Findings:**
    *   **Nasal distortion**: Confluence of the thick papules can heavily distort nasal architecture.
    *   **[[Alopecia Areata|Alopecia]]**: Loss of hair frequently affects the eyebrows and eyelashes; however, the scalp is characteristically spared.

> [!warning] Diagram Alert
> Illustration of a patient's face highlighting the midface, glabella, and chin heavily populated with 1-3mm spiny, keratotic papules, accompanied by missing eyebrows and eyelashes but a normal scalp hairline.

#### Histopathology
A skin biopsy provides a characteristic and diagnostic appearance:
*   **Follicular Architecture:** Massively distended, **bulbous follicles**.
*   **Cellular Changes:** Marked expansion of the **inner root sheath cells**.
*   **Inclusions:** Presence of numerous **trichohyaline granules**.
*   **Cornification:** Demonstrates abrupt, **inner root sheath-type cornification**.
*   **Hair Shaft:** The affected follicles may contain abortive **hair shaft-like material**.

#### Diagnostic Evaluation
Aside from classic clinical and histological findings, advanced techniques confirm the viral etiology:
*   **Electron microscopy**: Demonstrates numerous **viral particles** within the affected **hair follicles**.
*   **[[Immunohistochemistry]]**: Used to identify viral components within the tissue.
*   **Viral load measurements**: Quantifying the virus in the tissue strongly indicates its etiologic role.

### Differential Diagnosis
Because of the prominent midfacial involvement and nasal distortion, Trichodysplasia spinulosa can clinically mimic other facial dermatoses. 

| **Condition** | **Distinguishing Clinical Features** | **Pathological Findings** |
| :--- | :--- | :--- |
| **Trichodysplasia spinulosa** | Occurs in the immunosuppressed; prominent keratotic spines; eyebrow/eyelash alopecia. | Expanded inner root sheath, bulbous follicles, viral particles on EM. |
| **[[Rosacea]]** | Immunocompetence typical; background of erythema and telangiectasia; lacks central keratotic spines. | Granulomatous or non-granulomatous perifollicular inflammation; no viral inclusions. |
| **[[Sarcoidosis]]** | Can cause nasal distortion (lupus pernio); systemic involvement (lungs, lymph nodes). | Naked epithelioid granulomas lacking viral elements. |

---
**💡 Mnemonic for Trichodysplasia Spinulosa: S-P-I-N-E-S**
*   **S**piny papules (keratotic white excrescence)
*   **P**olyomavirus (TSPyV)
*   **I**mmunosuppressed hosts (Transplants, malignancies)
*   **N**asal distortion (mimics rosacea/sarcoidosis)
*   **E**yebrow/Eyelash alopecia
*   **S**heath expansion (Inner root sheath cells)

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
