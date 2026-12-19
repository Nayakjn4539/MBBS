---
status: pending
tags: []
subject: Dermatology
topic: Bacterial Infections
up: 50
---

# Ecthyma

Ecthyma is a deep, ulcerative variant of [[impetigo]] that extends into the dermis. Because of its depth of tissue involvement, it presents with distinct morphological features and characteristically heals with scarring. 

#### **Etiology and Pathogenesis**
*   **Primary Pathogen:** The condition is primarily initiated by beta-hemolytic streptococci, specifically Group A Streptococci (e.g., [[Streptococcus pyogenes]]).
*   **Mechanism:** The infection usually begins in the superficial [[epidermis]] (often as a progression from impetigo) but aggressively penetrates into the deeper dermal layers, creating a highly inflammatory, necrotic base. Outbreaks can sometimes be traced to a highly infective clone of Streptococcus pyogenes. 

#### **Clinical Features**
*   **Site of Predilection:** Lesions most commonly involve the lower extremities (legs).
*   **Morphological Evolution:**
    1.  **Initial Stage:** Begins as a vesicle or vesicopustule that arises over a highly inflamed, erythematous base.
    2.  **Crust Formation:** The lesion rapidly develops into a dry, hard, and firmly adherent chocolate brown crust.
    3.  **Ulceration:** Removal or avulsion of this heaped-up crust reveals a purulent, shallow, and irregular ulcer with a raw base.
*   **Resolution:** Unlike superficial impetigo, ecthyma heals with a visible [[Secondary Skin Lesions#Scar|scar]] due to the destruction of the dermal tissue.

> [!warning] Diagram Alert
> cross-section of skin comparing superficial impetigo in the epidermis with ecthyma extending deeply into the dermis, forming a crust-covered ulcer

#### **Differential Diagnosis: Ecthyma vs. Ecthyma Gangrenosum**
It is vital to distinguish classic streptococcal ecthyma from ecthyma gangrenosum. 
*   Ecthyma gangrenosum is a severe, distinct clinical entity classically associated with [[Pseudomonas aeruginosa]] septicemia.
*   It presents as necrotic, hemorrhagic crusted ulcers, typically in immunocompromised patients, and requires immediate systemic therapy directed at gram-negative organisms.

#### **Management and Treatment**
Effective management combines local wound care with appropriate antimicrobial therapy. The choice of antibiotics depends on the severity and extent of the lesions.

**1. General & Local Measures**
*   **Degerming:** Cleansing the skin and removing the bacteria-laden crusts and cellular debris is of paramount importance.
*   **Compresses:** Softening and removing the crusts can be effectively achieved using saline or potassium permanganate compresses.

**2. Pharmacological Therapy**

| Treatment Modality | Medication Options | Dosage & Administration |
| :--- | :--- | :--- |
| **Topical Antibiotics** | [[Mupirocin]], sodium fusidate, [[gentamicin]], [[framycetin]], nitrofurazone | Applied locally after crust removal; adequate for mild, highly localized infections. |
| **Systemic Antibiotics** | Procaine penicillin | 8 to 10 lac units, intramuscularly daily (after test dose). |
| | [[Ampicillin]] | 250 to 500 mg orally, four times a day. |
| | [[Cloxacillin]] | 250 to 500 mg orally, four times a day. |
| | [[Erythromycin]] | 250 to 500 mg orally, four times a day. |
| | Cephalexin | 250 to 500 mg orally, four times a day. |

*(Note: Systemic therapy is specifically indicated when there are systemic signs of illness, the infection is widespread, in the setting of an epidemic, or when patients fail to respond to topical therapy. Children are also generally managed better with systemic therapy.)*

#### **Mnemonic for Ecthyma**
To remember the key features of the disease, use the mnemonic **"ECTHYMA"**:
*   **E**xtremities (Most common site is the lower extremities)
*   **C**hocolate brown crust (Hard and adherent)
*   **T**issue depth (Deep variant of impetigo reaching the dermis)
*   **H**eals with scar
*   **Y**ucky ulcer (Purulent, irregular ulcer underneath the crust)
*   **M**icrobe: Group A Streptococci
*   **A**ntibiotics (Requires topical or systemic penicillinase-resistant penicillins/macrolides)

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
