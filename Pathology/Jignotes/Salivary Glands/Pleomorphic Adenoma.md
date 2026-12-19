---
status: pending
tags: []
subject: Pathology
topic: Salivary Glands
up: 561
---

# Pleomorphic Adenoma

### Pleomorphic Adenoma (Mixed Salivary Tumor)

Pleomorphic adenoma is the most common benign tumor of the salivary glands. It is characterized by its biphasic nature, showing divergent differentiation into both epithelial/myoepithelial cells and mesenchymal-like stromal elements, all derived from a single clone (either a ductal reserve cell or a myoepithelial cell). 

#### Epidemiology and Location
*   **Incidence:** Accounts for 65–80% of all salivary gland tumors and over 90% of all benign salivary gland neoplasms.
*   **Age and Gender:** Most commonly presents in the 4th to 6th decades of life (30–60 years), with a slight female predilection.
*   **Most Common Sites:** 
    *   **Major salivary glands:** The parotid gland is the most frequent site (superficial lobe is predominantly affected). It is also seen in the submandibular gland.
    *   **Minor salivary glands:** The palate is the most common intraoral site.

#### Clinical Presentation
*   Presents as a slow-growing, painless, mobile, and firm, circumscribed swelling, typically at the angle of the jaw (when involving the parotid).
*   Typically lacks facial nerve involvement in its benign, uncomplicated state.

#### Gross Pathology
*   **Appearance:** Usually a small to large (can reach several centimeters), well-circumscribed, round to oval mass.
*   **Capsule:** It is generally encapsulated, but the capsule is frequently incomplete. Small islands of tumor cells often project through the capsule into the surrounding normal salivary tissue. This is a critical surgical consideration.
*   **Cut Surface:** Solid, grey-white, and firm. It commonly displays semitranslucent, gelatinous, or myxoid areas and bluish chondroid areas (resembling cartilage).

> [!warning] Diagram Alert
> gross section of a parotid gland revealing a well-circumscribed lobulated grey-white tumor with gelatinous and chondroid areas

#### Microscopic Pathology (Histopathology)
The hallmark of pleomorphic adenoma is its morphological diversity (pleomorphism) of both epithelial and stromal components. 

*   **Epithelial and Myoepithelial Elements:** 
    *   Composed of cuboidal cells, columnar cells, and myoepithelial cells.
    *   These cells arrange themselves in varied architectural patterns: ducts, acini, tubules, solid sheets, and interlacing strands.
    *   The inner layer of ducts is usually lined by epithelial cells, while the outer layer consists of myoepithelial cells.
*   **Mesenchymal-like Stroma:** 
    *   The stroma is highly characteristic and is produced by the myoepithelial cells.
    *   It contains loose myxoid stroma, mucoid material, and pseudocartilage (chondroid matrix). 
    *   Occasionally, foci of bone (osseous tissue) or adipose tissue may also be present.

> [!warning] Diagram Alert
> microscopic view showing a biphasic tumor with ductal epithelial structures surrounded by abundant myxoid and chondroid stroma

| Feature | Epithelial Component | Stromal Component |
| :--- | :--- | :--- |
| **Cell Types** | Ductal cells, myoepithelial cells | Spindle cells, stellate cells |
| **Patterns** | Tubules, acini, solid cords, sheets | Myxoid matrix, chondroid matrix (pseudocartilage) |
| **Origin** | Ductal reserve cell | Produced by the neoplastic myoepithelial cells |

#### Cytopathology (Fine Needle Aspiration Cytology - FNAC)
*   **Smear Cellularity:** Highly cellular smears.
*   **Epithelial Cells:** Found in cohesive clusters, sheets, and singly scattered.
*   **Stroma:** Presence of characteristic fibrillary myxoid stroma or pseudochondroid stroma which stains pink/magenta on Romanowsky stains (like Giemsa).

#### Complications and Prognosis
*   **Recurrence:** There is a high rate of recurrence if the tumor is simply "enucleated" rather than widely excised. This is due to the small, microscopic islands of tumor that extend through the incomplete capsule, which are left behind during incomplete surgery.
*   **Malignant Transformation:** 
    *   Approximately 2–5% of cases undergo malignant transformation, forming a carcinoma ex pleomorphic adenoma (or malignant mixed tumor). 
    *   *Risk factors:* Long-standing tumors (present for 10-15 years) or recurrent adenomas (typically in the 6th decade).
    *   *Clinical signs of malignancy:* Sudden rapid increase in size, development of pain, ulceration, and the onset of facial palsy (due to invasion of the [[facial nerve]] running through the parotid).

> **Mnemonic:** 
> To remember the components of the biphasic structure, think of **E**very **M**orning **M**akes **C**artilage:
> **E** - **E**pithelial cells (ducts/acini)
> **M** - **M**yoepithelial cells
> **M** - **M**yxoid stroma
> **C** - **C**hondroid stroma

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
