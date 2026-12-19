---
status: pending
tags: []
subject: Gynaecology
topic: Benign Diseases Of The Vulva
up: 196
---

# Intertrigo

### **Intertrigo of the Vulva**

**Definition**
Intertrigo is a superficial inflammatory dermatitis occurring on two closely opposed skin surfaces. In the context of the vulva, it commonly affects the genitocrural folds (where the inner thigh meets the perineum), the interlabial sulci, and the gluteal cleft. It is often classified under red patches and plaques of the vulva.

---

### **Etiopathogenesis**
The condition arises from a combination of mechanical and environmental factors that damage the stratum corneum:

*   **Friction:** Constant rubbing of skin against skin causes mechanical irritation.
*   **Moisture (Maceration):** Trapped sweat, urine (in cases of [[incontinence]]), and vaginal discharge lead to maceration (softening and breaking down of the skin).
*   **Heat:** Increased local temperature in deep folds promotes microbial overgrowth.
*   **Secondary Infection:** The damaged skin barrier becomes a breeding ground for microorganisms, most notably [[Candida albicans]] and bacteria (e.g., *Staphylococcus*, *Streptococcus*, *Corynebacterium*).

**Risk Factors**
*   **[[Obesity]]:** Deep skin folds trap moisture and increase friction.
*   **[[Diabetes Mellitus]]:** Predisposes patients to cutaneous infections, particularly candidiasis.
*   **Hyperhidrosis:** Excessive sweating.
*   **Urinary Incontinence:** Provides a constant source of moisture and irritants.
*   **Tight Clothing:** Synthetic undergarments retain heat and moisture.

---

### **Clinical Features**

**Symptoms**
*   **Pruritus (Itching):** Often intense.
*   **Burning sensation:** Particularly if the skin surface is eroded.
*   **Pain:** Associated with fissuring or secondary bacterial infection.

**Signs**
*   **Erythema:** Bright red or reddish-brown patches found symmetrically on both sides of the skin fold ("mirror-image" effect).
*   **Maceration:** The skin may appear soggy or whitened.
*   **Erosion and Fissuring:** Linear cracks may develop in the depth of the fold.
*   **Exudation:** Weeping of the skin surface.
*   **Pustules/Satellite Lesions:** If secondary [[candidiasis]] is present, small pustules may be seen just outside the main margin of the erythema.

> [!warning] Diagram Alert
> Illustration of the vulva and genitocrural folds showing bilateral erythema and satellite lesions typical of candidal intertrigo

---

### **Differential Diagnosis**
It is crucial to differentiate simple intertrigo from other vulvar dermatoses that present as red patches,:

| Condition | Key Distinguishing Features |
| :--- | :--- |
| **Vulvar Candidiasis** | Thick curd-like discharge, satellite lesions, intense itching. |
| **[[Psoriasis]] (Inverse)** | Well-demarcated salmon-pink plaques, usually lacks scale in folds; look for lesions elsewhere (scalp, nails). |
| **[[Tinea Cruris]]** | Annular lesions with a raised, scaly active border and central clearing. |
| **Erythrasma** | Bacterial infection (*Corynebacterium minutissimum*); appears reddish-brown; fluoresces coral-red under Wood's lamp. |
| **[[Acute Eczematous Dermatitis\|Contact Dermatitis]]** | History of new hygiene products, soaps, or laundry detergents. |
| **[[Lichen Simplex Chronicus]]** | Thickened, leathery skin (lichenification) due to chronic scratching. |

---

### **Management**

The goal is to eliminate moisture, reduce friction, and treat secondary infection.

**1. General Measures**
*   **Keep the area dry:** This is the cornerstone of treatment. Patients are advised to pat dry after washing or use a hair dryer on a cool setting to dry the folds thoroughly.
*   **Aeration:** Exposure to air promotes healing.
*   **Clothing:** Wear loose-fitting, cotton underwear; avoid tight synthetic clothing or pantyhose.
*   **Weight Loss:** Essential in obese patients to reduce the depth of skin folds.
*   **Correct Incontinence:** Manage urinary or fecal leakage to prevent ongoing irritation.

**2. Medical Therapy**
*   **Barrier Agents:** Application of ointments containing zinc oxide or petrolatum protects the skin from moisture and friction.
*   **Topical Steroids:** Mild corticosteroids (e.g., 1% [[hydrocortisone]]) are used to reduce inflammation and itching. Potent fluorinated steroids should be avoided in skin folds to prevent atrophy.
*   **Antifungals:** If yeast is suspected or confirmed (very common), a topical antifungal/steroid combination (e.g., [[clotrimazole]] or [[miconazole]]) is indicated.
*   **Antibiotics:** Topical or systemic antibiotics are reserved for secondary bacterial infections (e.g., Erythrasma or streptococcal dermatitis).

**3. Specific Treatment for Recurrent Cases**
*   If associated with **[[Seborrheic dermatitis]]**: Use ketoconazole cream.
*   If ulceration is present: Rule out other causes of genital ulcers (e.g., Herpes, Syphilis).

---

### **Mnemonic for Management: "DRY"**
*   **D**: **D**ry the area (hair dryer, cotton).
*   **R**: **R**educe friction (barrier creams, weight loss).
*   **Y**: **Y**east treatment (antifungals often needed).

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
