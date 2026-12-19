---
status: pending
tags: []
subject: Community medicine
topic: Hospital Waste Management
up: 488
---

# Colour coding used in hospital waste segregation

### **Biomedical Waste (BMW) Segregation and Colour Coding**

The segregation of hospital waste is the most crucial step in Biomedical Waste (BMW) Management. It prevents the mixing of infectious waste with non-infectious general waste, thereby reducing the risk of cross-contamination, hospital-acquired infections, and the overall cost of waste disposal. 

The colour-coding guidelines for BMW segregation in India are strictly dictated by the **Bio-Medical Waste Management Rules, 2016** (amended thereafter).

> [!warning] Diagram Alert
> A visual flowchart showing four different coloured bins (Yellow, Red, White, Blue) and one Black bin, each labelled with the specific types of waste they collect and their respective biohazard symbols.

---

#### **Colour Coding and Segregation Table (As per BMW Rules, 2016)**

| Colour Category | Type of Container/Bag | Type of Waste Disposed | Treatment and Disposal Options |
| :--- | :--- | :--- | :--- |
| **Yellow** | Non-chlorinated plastic bags or containers | **Human & Animal Anatomical Waste:** Tissues, organs, body parts, fetuses. <br><br> **Soiled Waste:** Items contaminated with blood/body fluids (cotton swabs, dressings, plaster casts). <br><br> **Expired/Discarded Medicines:** Including cytotoxic drugs. <br><br> **Chemical Waste:** Used/discarded disinfectants. <br><br> **Microbiology/Biotechnology Waste:** Lab cultures, live/attenuated vaccines, blood bags. <br><br> **Discarded Linen:** Mattresses/beddings contaminated with blood. | **Incineration** or Plasma Pyrolysis or Deep Burial. <br><br> *(Liquid chemical waste is pre-treated and disposed into drains)*. |
| **Red** | Non-chlorinated plastic bags or containers | **Contaminated Waste (Recyclable):** <br> Disposable items made of plastic or rubber. <br> Examples: IV tubes, plastic bottles, catheters, urine bags, syringes (<u>without needles</u>), vacutainers, and rubber gloves. | **Autoclaving** / Microwaving / Hydroclaving. <br><br> Followed by **Shredding / Mutilation** and sent to authorized recyclers (Not to be sent to landfill). |
| **White** (Translucent) | Puncture-proof, Leak-proof, Tamper-proof containers | **Waste Sharps (including Metals):** <br> Needles, syringes with *fixed* needles, scalpels, blades, or any contaminated sharp object that can cause punctures/cuts. | **Autoclaving** / Dry Heat Sterilization. <br><br> Followed by shredding / mutilation / encapsulation in a metal container or cement concrete, then sent to iron foundries or designated sharp pits. |
| **Blue** | Cardboard boxes with blue coloured marking | **Glassware:** Broken/discarded and contaminated glass, medicine vials, and ampoules (except those with cytotoxic waste). <br><br> **Metallic Body Implants**. | **Disinfection** (Sodium Hypochlorite) / Autoclaving / Microwaving. <br><br> Followed by **Recycling**. |
| **Black** | Black plastic bags | **General/Municipal Waste:** <br> Non-infected, non-hazardous waste like kitchen food waste, paper, packaging material, empty wrappers, and fruit peels. | Disposal at **Municipal landfill sites / dumpsites**. |

---

### **Mnemonics for Exam Retention** 

To quickly recall which waste goes into which coloured bin, use this funny and highly effective mnemonic:
> **"<u>Y</u>ucky <u>P</u>arts, <u>R</u>ubber <u>P</u>lastics, <u>W</u>ar <u>W</u>eapons, <u>B</u>roken <u>B</u>ottles, <u>B</u>oring <u>G</u>arbage"**

*   **Y**ucky **P**arts $\rightarrow$ **Y**ellow (Anatomical parts, pus, blood, infectious cultures, chemicals). *If it is yucky, burns, or bleeds, it goes in Yellow.*
*   **R**ubber **P**lastics $\rightarrow$ **R**ed (Recyclable plastics, IV sets, catheters, gloves). *Remember: **R**ed = **R**ubber/Plastic for **R**ecycling.*
*   **W**ar **W**eapons $\rightarrow$ **W**hite (Sharps, needles, scalpels, blades). *Remember: White is for anything that can cut or stab you.*
*   **B**roken **B**ottles $\rightarrow$ **B**lue (Glassware, ampoules, metallic implants). *Remember: **B**lue = **B**roken glass & **B**ones (implants).*
*   **B**oring **G**arbage $\rightarrow$ **B**lack (General office and food waste).

---

### **Clinical Relevance & Public Health Importance**

*   **Prevention of Needle-Stick Injuries:** Improper disposal of sharps into general waste or thin plastic bags heavily exposes healthcare workers, sanitation staff, and rag-pickers to lethal needle-stick injuries. This is the primary route for occupational transmission of **HIV, Hepatitis B (HBV), and Hepatitis C (HCV)**. 
*   **Prevention of Nosocomial Infections:** Storing infected waste (like soiled dressings and lab cultures) for prolonged periods without proper segregation breeds resilient, drug-resistant superbugs within the hospital environment, directly increasing the incidence of hospital-acquired (nosocomial) infections.
*   **Environmental Protection & Cost-Effectiveness:** Only about *10% to 25%* of hospital waste is actually hazardous/infectious, while the remaining 75% to 90% is general waste. If infectious waste is thrown into general waste (Black bin), the *entire* batch becomes contaminated and must be treated as hazardous. Proper segregation limits the volume of waste requiring expensive treatments like incineration (Yellow bin) or autoclaving, saving millions in healthcare costs. 
*   **Prevention of Re-use:** Syringes and plastic IV bottles are explicitly shredded or mutilated after Red-bin collection and chemical treatment to ensure they cannot be washed, repacked, and illegally sold back into the market.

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
