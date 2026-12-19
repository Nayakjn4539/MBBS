---
status: pending
tags: []
subject: Surgery
topic: Abdomen-Rectum And Anus
up: 400
---
# condyloma Accuminata

# Condyloma Acuminata

### Definition
**Condyloma Acuminata**, commonly known as **anogenital warts**, are benign, proliferative, viral-induced lesions of the skin and mucous membranes of the anogenital region.

### Aetiology
*   **Causative Agent:** [[Human Papilloma Virus|Human Papillomavirus]] (HPV), specifically the "papilloma variant virus".
*   **Transmission:** Primarily through sexual contact.
*   **Risk Factors:** High-risk sexual behavior, immunosuppression (e.g., HIV).

### Clinical Features
The presentation is often characteristic, but careful inspection is required to differentiate from other pathologies.

*   **Morphology:**
    *   **Multiple**: Lesions are rarely solitary.
    *   **Pedunculated**: Often have a stalk.
    *   **Papilla-like**: Soft, fleshy projections.
    *   **Warty**: Cauliflower-like appearance in later stages.
*   **Symptoms:**
    *   **Itching (Pruritus):** A common early complaint.
    *   **Discomfort:** Sensation of a lump or foreign body.
    *   **Pain:** Often due to local irritation.
    *   **Ulceration:** Can occur secondary to friction or rubbing against clothes.
    *   **Discharge:** May be moist with foul-smelling discharge.
    *   **Bleeding:** Can occur on touch or trauma.

### Anatomical Distribution
These lesions can involve a wide area of the anogenital region:
*   **Perineum**
*   **Perianal region** and **Anal canal**
*   **External Genitalia:**
    *   **Males:** Glans, prepuce, shaft of the penis, scrotum.
    *   **Females:** Labia majora, labia minora, vagina, cervix.

### Associations
It is crucial to screen patients for co-existing [[Sexually Transmitted Diseases]] (STDs), as coinfection is common.
*   [[Human Immunodeficiency Virus]] (HIV)
*   Gonorrhoea
*   [[Syphilis]]

### Differential Diagnosis
It is vital to distinguish Condyloma Acuminata from other lesions, particularly those associated with syphilis and malignancy.

| Condition | Characteristic Features |
| :--- | :--- |
| **[[Condyloma Acuminata]]** | Multiple, pedunculated, papilla-like, warty lesions. Viral origin. |
| **Condyloma Lata** | Flat, raised, white/pale, hypertrophied epithelium. Occurs at mucocutaneous junctions. Moist and highly contagious. A manifestation of **Secondary Syphilis**. |
| **Anal Carcinoma** | Ulcerative lesion with everted edges, induration, and bloody discharge. Proliferative growth. |
| **[[Hemorrhoids]]** (Piles) | Vascular cushions; internal piles are covered by mucosa, external piles by skin. Can be confused with warts if thrombosed or tagged. |
| **Amelanotic Melanoma** | Rare; can be mistaken for thrombosed piles or warts. |

### Giant Condyloma Acuminata
Also known as the **Buschke-Löwenstein Tumour**.
*   **Nature:** A rare, slow-growing, locally invasive verrucous carcinoma.
*   **Behavior:** Although histologically benign, it is locally aggressive and destructive but **rarely metastasizes**.
*   **Virology:** Associated with **HPV types 6 and 11**.
*   **Treatment:** Requires **Wide Local Excision (WLE)**.

### Management
*   **Investigation:**
    *   **Biopsy:** Essential if the diagnosis is uncertain, if lesions are atypical, pigmented, indurated, or resistant to treatment, to rule out malignancy (Squamous Cell Carcinoma) or [[Verrucous Carcinoma]].
    *   **Screening:** Test for other STDs (VDRL/TPHA for syphilis, HIV screening).
*   **Treatment Modalities:**
    *   **Chemical/Topical:** Podophyllin, Trichloroacetic acid (TCA), Imiquimod.
    *   **Physical Ablation:** Cryotherapy, Electrocautery.
    *   **Surgical Excision:** Scissor excision or laser ablation, particularly for large or extensive lesions.

---
### Mnemonic: **WARTS**
*   **W**arty, cauliflower-like
*   **A**nogenital region
*   **R**ubbing causes ulceration
*   **T**ransmitted sexually (HPV)
*   **S**yphilis (Condyloma Lata) is the main DDx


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
