---
status: pending
tags: []
subject: Pathology
topic: Breast
up: 838
---

# Acute Mastitis

*Disclaimer: This response includes information from outside of the given sources, and you may want to independently verify that information.*


### Definition
**Acute Mastitis** is an acute, typically bacterial, inflammation of the **breast tissue**. It most frequently occurs during the first few weeks of **[[Physiology of Lactation|lactation]]** and is thus commonly referred to as **Puerperal Mastitis**.

### Aetiology
The condition is almost exclusively caused by bacterial infection gaining access through compromised integument.
*   **Most Common Organism**: **[[Staphylococcus aureus]]** (Typically causes localized, destructive infections leading to **abscess formation**).
*   **Less Common Organism**: **[[Streptococcus pyogenes]]** (Tends to cause a more diffuse, spreading infection or **[[cellulitis]]**).

### Pathogenesis
The development of **Acute Mastitis** follows a highly predictable sequence of events:

1.  **Trauma during nursing**: Improper latching or aggressive suckling by the infant creates **microtrauma**, resulting in **fissures** or cracks in the **nipple** and **areola**.
2.  **Portal of Entry**: These structural defects allow normal skin flora or bacteria from the infant's oral cavity to invade the **mammary ducts** and surrounding **stroma**.
3.  **Milk Stasis**: Blocked ducts or incomplete emptying of the breast leads to **stasis of milk**, which provides an exceptionally rich **culture medium** for bacterial proliferation.
4.  **Inflammatory Response**: Bacterial multiplication triggers a robust acute inflammatory response, recruiting **[[Leukocyte Classification#Neutrophils|neutrophils]]** and leading to tissue edema and hyperemia.

> [!warning] Diagram Alert
> Flowchart illustrating the pathogenesis of Acute Mastitis from nipple microtrauma and milk stasis to bacterial invasion, leading to acute inflammation and potential breast abscess formation

### Morphological Features
The pathology of **Acute Mastitis** is characterized by classic signs of acute suppurative inflammation.

**Gross Pathology:**
*   The affected **breast segment** is localized, swollen, erythematous, and warm to the touch.
*   If untreated, it may progress to a palpable fluctuant mass indicating a **Breast Abscess**.
*   The cut section of an abscess shows solitary or multiloculated **abscess cavities** filled with thick, yellowish **purulent exudate** (pus) and surrounded by a hyperemic rim.

**Microscopic Pathology:**
*   Extensive infiltration of the **ductal lumen** and **periductal stroma** by **polymorphonuclear leukocytes** (neutrophils) and **[[macrophages]]**.
*   **Liquefactive necrosis** of the **epithelial lining** of the **mammary ducts** and **acini**.
*   In advanced cases, coalescing areas of necrosis form a frank **abscess** walled off by **fibroblastic proliferation** and **granulation tissue**.
*   Engorgement of nearby blood vessels (**vascular congestion**).

### Clinical Features
Patients present with a combination of localized breast findings and systemic signs of infection.

*   *Localized*: Intense **breast pain**, localized erythema, induration, and warmth.
*   *Systemic*: Sudden onset of high fever, chills, **[[leukocytosis]]**, and **myalgia**.
*   *Secretory*: Occasionally, purulent **nipple discharge** may be observed.

**Mnemonic for Clinical Features:**
Think of the **PAIN** associated with the condition:
*   **P** - **Purulent discharge** / **Pyrexia** (fever)
*   **A** - **Acute onset**
*   **I** - **[[Inflammation]]** (red, hot, swollen, tender)
*   **N** - **Nursing mother**

### Complications
*   **Breast Abscess**: Requires prompt surgical incision and drainage.
*   **Fistula formation**: Rare abnormal communication between the ductal system and the skin.
*   **[[Sepsis|Septicemia]]**: If the localized infection disseminates systemically.
*   Premature cessation of **breastfeeding**.

### Differential Diagnosis
A critical clinical and pathological differential diagnosis is **Inflammatory Breast Carcinoma**, which can mimic acute infection.

| Feature | Acute Mastitis | Inflammatory Breast Carcinoma |
| :--- | :--- | :--- |
| **Patient Profile** | Usually lactating/nursing young women | Usually non-lactating, older women |
| **Onset** | Sudden, acute | Insidious, subacute |
| **Fever/Chills** | Prominent | Usually absent |
| **Response to Antibiotics** | Rapid improvement | No response |
| **Skin Changes** | Localized erythema and warmth | Widespread erythema, classic **Peau d'orange** |
| **Microscopy** | **Neutrophilic infiltrate**, bacteria | **Tumour emboli** obstructing **dermal lymphatics** |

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
