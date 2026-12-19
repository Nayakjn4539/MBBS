---
status: pending
tags: []
subject: Community medicine
topic: Hospital Waste Management
up: 492
---

# Define the categories, colour coding and containers used

### **Biomedical Waste Management: Categories, Colour Coding, and Containers**

Biomedical waste (BMW) generated during diagnosis, treatment, or immunization must be scientifically segregated at the source. According to the **Bio-Medical Waste Management Rules, 2016 (amended in 2018)**, biomedical waste is classified into four major colour-coded categories. 

> [!warning] Diagram Alert
> A visual flowchart showing the four colour-coded bins (Yellow, Red, White, Blue) with examples of biomedical waste dropping into their respective bins

#### **1. YELLOW CATEGORY**
This category deals with highly infectious, anatomical, and chemical wastes that primarily require disposal by **incineration or deep burial**.

*   **Type of Container:** Yellow-coloured, non-chlorinated plastic bags or containers.
*   **Types of Waste Included:**
    1.  *Human Anatomical Waste:* Human tissues, organs, body parts, and fetus below the viability period.
    2.  *Animal Anatomical Waste:* Experimental animal carcasses, body parts, and tissues.
    3.  *Soiled Waste:* Items contaminated with blood or body fluids (e.g., dressings, plaster casts, cotton swabs, bags containing residual blood).
    4.  *Expired or Discarded Medicines:* Pharmaceutical waste, antibiotics, and cytotoxic drugs (including contaminated glass/plastic ampoules).
    5.  *Chemical Waste:* Discarded disinfectants and chemicals used in biological production.
    6.  *Chemical Liquid Waste:* Silver X-ray developing liquid, discarded formalin, aspirated body fluids, and floor washings.
    7.  *Discarded Linen:* Mattresses and beddings contaminated with blood or body fluids.
    8.  *Microbiology & Biotechnology Waste:* Blood bags, laboratory cultures, live/attenuated vaccines, human and animal cell cultures, and residual toxins.

#### **2. RED CATEGORY**
This category deals with contaminated, recyclable plastic wastes that require **autoclaving, microwaving, or hydroclaving** followed by shredding. 

*   **Type of Container:** Red-coloured, non-chlorinated plastic bags or containers.
*   **Types of Waste Included:**
    *   *Contaminated Waste (Recyclable):* Wastes generated from disposable items.
    *   IV tubes and sets, catheters, and urine bags.
    *   Syringes (without needles or with fixed needles cut) and vacutainers.
    *   Used gloves and plastic bottles.

#### **3. WHITE (TRANSLUCENT) CATEGORY**
This category strictly deals with sharp objects capable of causing punctures or cuts, which require **dry heat sterilization or autoclaving** followed by encapsulation or shredding.

*   **Type of Container:** Puncture-proof, leak-proof, and tamper-proof translucent containers.
*   **Types of Waste Included:**
    *   *Waste Sharps (Including Metals):* Used, discarded, and contaminated metal sharps.
    *   Needles and syringes with fixed needles.
    *   Needles from needle-tip cutters or burners.
    *   Scalpels, blades, or any other contaminated sharp object.

#### **4. BLUE CATEGORY**
This category deals with broken glass and metallic body parts that are sterilized and sent for recycling.

*   **Type of Container:** Cardboard boxes with blue-coloured markings.
*   **Types of Waste Included:**
    *   *Glassware:* Broken, discarded, or contaminated glass, including medicine vials and ampoules (except those contaminated with cytotoxic wastes, which go to the yellow bag).
    *   *Metallic Body Implants:* Orthopedic implants retrieved from patients.

---

### **Summary Table of Segregation at Source**

| Colour Coding | Type of Container | Major Waste Categories |
| :--- | :--- | :--- |
| **Yellow** | Non-chlorinated plastic bags | Human/animal tissues, soiled cotton/dressings, expired medicines, lab cultures, chemical wastes. |
| **Red** | Non-chlorinated plastic bags | Recyclable contaminated plastics (IV sets, catheters, urine bags, gloves, syringes without needles). |
| **White (Translucent)** | Puncture-proof, tamper-proof containers | Metal sharps (needles, scalpels, blades, fixed-needle syringes). |
| **Blue** | Cardboard boxes with blue marking | Broken glassware, medicine vials, metallic body implants. |
| **Black*** | Ordinary plastic bags | *General Municipal Waste* (Food waste, wrappers, paper) - Disposed of via municipal dumpsites. |

*\*Note: The Black category is for general municipal waste and is kept completely separate from infectious biomedical waste.*

---

### **Mnemonics for Exam Readiness**

**"Yellow Yuck, Red Rubber, White Weapons, Blue Broken glass, Black Bakwas"**
*   **<u>Y</u>ellow = <u>Y</u>ucky:** All things "yucky" (Human tissues, blood-soaked cotton, lab cultures, toxic expired meds).
*   **<u>R</u>ed = <u>R</u>ubber & <u>R</u>ecyclables:** Flexible plastic and rubber (IV tubes, catheters, gloves, plastic syringes).
*   **<u>W</u>hite = <u>W</u>eapons:** Anything that can stab or cut you (Needles, scalpels, blades—must be in puncture-proof containers).
*   **<u>B</u>lue = <u>B</u>roken Glass & <u>B</u>ody Metals:** Fragile glass ampoules, broken vials, and metallic orthopedic implants.
*   **<u>B</u>lack = <u>B</u>akwas (Trash):** General non-infectious waste (Food, paper, packaging).

---

### **Clinical Relevance**
Improper segregation of biomedical waste is a major public health hazard. If highly infectious waste (Yellow) gets mixed with general waste (Black), the *entire* bulk of municipal garbage becomes a biohazard, endangering the lives of sanitation workers, rag-pickers, and the community. Syringes and needles (White/Red) disposed of improperly are the leading cause of occupational needle-stick injuries, directly transmitting lethal blood-borne pathogens like **HIV, Hepatitis B, and Hepatitis C**. Proper segregation at the source limits this risk and drastically reduces the cost and environmental burden of incinerating non-infectious waste.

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
