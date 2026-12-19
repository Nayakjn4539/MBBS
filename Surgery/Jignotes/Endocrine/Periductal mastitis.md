---
status: pending
tags: []
subject: Surgery
topic: Endocrine
up: 193
---

# Periductal mastitis

### Introduction and Terminology

**Periductal mastitis** is a chronic inflammatory condition of the subareolar ducts. It is a distinct entity from lactational mastitis and is often a recurrent and troublesome condition. It is frequently associated with specific synonyms in surgical literature:

- Zuska-Atkins disease
- Recurrent subareolar abscess
- Mammary duct fistula
- Mammary fistula of Atkins

### Aetiology and Pathogenesis

The condition is strongly associated with a history of **smoking**. It is not typically related to lactation or pregnancy.

**Pathophysiology:**

1.  **Metaplasia:** The primary event is squamous metaplasia of the cuboidal epithelium lining the lactiferous ducts.
2.  **Obstruction:** The metaplastic squamous cells shed keratin, forming keratin plugs that obstruct the ducts.
3.  **Inflammation:** The duct walls become weakened and eventually rupture, spilling keratin and amorphous debris into the surrounding periductal tissue.
4.  **Infection:** This debris incites an intense inflammatory reaction (chemical mastitis) and secondary bacterial infection, often by mixed flora including **anaerobes** (e.g., _Bacteroides_) and _Staphylococcus_.
5.  **Abscess/Fistula:** This leads to the formation of a subareolar abscess, which may rupture spontaneously to form a mammary duct fistula.

> [!warning] Diagram Alert
> Cross-section of the nipple-areolar complex showing a keratin-plugged lactiferous duct, proximal dilation, and rupture leading to a fistulous track opening at the areolar margin

### Clinical Features

Periductal mastitis typically affects women of reproductive age but can occur in postmenopausal women.

- **Pain:** Often presents as non-cyclical mastalgia (chronic, unilateral, burning or dragging pain).
- **Swelling:** May present as a recurrent subareolar abscess or an inflammatory mass. It is often described as an **"evanescent mass"** (a mass that appears during inflammation and disappears after resolution/antibiotics).
- **Nipple Changes:** [[Nipple Disorders#Nipple Retraction|Nipple retraction]] or inversion may occur due to fibrosis and shortening of the ducts (duct ectasia is a differential or concurrent finding).
- **Discharge:** Purulent or serous nipple discharge may be present.
- **Fistula:** A chronic discharging sinus or mammary fistula typically appearing at the vermilion border of the areola.

### Differential Diagnosis

It is crucial to differentiate periductal mastitis from malignant and specific infective conditions.

| Condition                                                                 | Key Differentiating Features                                                                                                |
| :------------------------------------------------------------------------ | :-------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------- |
| **[[Breast Carcinoma#Carcinoma of the Breast\|Carcinoma of the breast]]** | Hard, irregular mass; bloody discharge; skin tethering/dimpling; lymphadenopathy. (Inflammatory carcinoma mimics mastitis). |
| **Tuberculosis of the breast**                                            | Multiple chronic abscesses/sinuses; bluish discoloration of skin; undermined edges; positive AFB/GeneXpert.                 |
| **Paget's disease of the nipple**                                     | Eczematous lesion of nipple/areola; ulceration; destruction of nipple; underlying lump.                                     |
| \*\*[[Pathology/Jignotes/Breast/Duct Ectasia                              | Duct Ectasia]]\*\*                                                                                                          | Dilated ducts; slit-like nipple retraction; often bilateral; thick/pasty discharge (greenish/black). |

### Investigations

- **Imaging:**
  - **Ultrasound (USG):** To identify abscess collections and guide aspiration.
  - **Mammography**: Essential to rule out underlying malignancy, especially if a mass or microcalcifications are present.
- **Microbiology:**
  - Culture and sensitivity of nipple discharge or pus from the abscess. Specific request for anaerobic culture should be made.
- **Histopathology:**
  - If a mass is persistent or suspicious, Core needle biopsy is indicated to exclude carcinoma.

### Management

Management is often difficult due to high recurrence rates.

**1. Conservative and Medical Management**

- **Antibiotics:** Empirical therapy should cover anaerobes. A combination of **Co-amoxiclav** and **Metronidazole** is often used.
- **Smoking Cessation:** This is the most critical lifestyle modification. Patients must be encouraged to stop smoking to prevent recurrence.
- **Pain Management:** NSAIDs and proper breast support.

**2. Surgical Management**

- **Acute Abscess:**
  - **Aspiration:** Ultrasound-guided aspiration is the first line for cysts/abscesses.
  - **Incision and Drainage (I&D):** If aspiration fails or the skin is thinning/necrosing. Note: Simple I&D often leads to recurrence or fistula formation if the underlying diseased duct is not addressed.
- **Chronic/Recurrent Disease (Fistula):**
  - **Fistulectomy:** Excision of the fistula track.
  - **Hadfield's procedure (Cone Excision):** Excision of the major lactiferous ducts (cone excision of all affected ducts) is performed for recurrent subareolar abscesses or persistent discharge.
  - **Total Duct Excision:** Required for persistent or severe recurrent disease to remove the nidus of infection (the keratin-plugged ducts).

> **Mnemonic for Periductal Mastitis: "SMOKER"**
>
> - **S**moking (Major risk factor)
> - **M**etaplasia (Squamous)
> - **O**bstruction (Keratin plugs)
> - **K**eratin debris causing inflammation
> - **E**vanescent mass / **E**xcision of ducts (Treatment)
> - **R**ecurrent abscess/Retraction of nipple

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
