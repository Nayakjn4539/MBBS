---
status: pending
tags: []
subject: Community medicine
topic: Hospital Waste Management
up: 491
---

# Explain how hospital waste is segregated and its disposal

### **Biomedical Waste (BMW) Segregation and Disposal**

Proper segregation, collection, treatment, and disposal of biomedical waste is crucial for preventing hospital-acquired infections and environmental health hazards. According to the **Bio-Medical Waste Management Rules (2016)**, healthcare waste is segregated at the point of generation into highly specific, color-coded categories. 

> [!warning] Diagram Alert
> A flowchart depicting the step-by-step journey of hospital waste from generation at the bedside/operation theatre, to color-coded segregation, transport, and final treatment facilities like incinerators or autoclaves

#### **1. Color-Coded Segregation of Hospital Waste**

Waste segregation must be done at the source using specific color-coded bags and containers. 

| Color Category | Type of Waste | Treatment and Final Disposal Options |
| :--- | :--- | :--- |
| **Yellow** (Non-chlorinated plastic bags) | **Anatomical & Infectious:** Human/animal tissues, body parts, fetus. <br> **Soiled Waste:** Blood-soaked cotton, dressings, plaster casts. <br> **Chemical/Pharmaceutical:** Expired or cytotoxic drugs, chemical liquids. <br> **Microbiology:** Lab cultures, live/attenuated vaccines. | **Incineration** or **Plasma Pyrolysis** or **Deep Burial**. |
| **Red** (Non-chlorinated plastic bags/containers) | **Contaminated Recyclables:** Disposable plastics/rubber like IV tubes, catheters, urine bags, gloves, and syringes (*without needles* or *with needles cut*). | **Autoclaving**, **Microwaving**, or **Hydroclaving** followed by **Shredding/Mutilation** to prevent reuse. |
| **White (Translucent)** (Puncture-proof, tamper-proof container) | **Waste Sharps:** Needles, syringes with fixed needles, scalpels, blades, and contaminated metal sharps that can cause puncture cuts. | **Autoclaving** or **Dry Heat Sterilization** followed by **Shredding/Encapsulation** and disposal in a sanitary landfill or iron foundry. |
| **Blue** (Cardboard boxes with blue marking) | **Glassware & Implants:** Broken or discarded contaminated glass, medicine vials, ampoules (except cytotoxic), and metallic body implants. | Disinfection (with **Sodium Hypochlorite**) or **Autoclaving/Microwaving** followed by **Recycling**. |
| **Black** (Plastic bags) | **General/Municipal Waste:** Food waste, sweeping from hospital premises, paper, packaging material (accounts for 75-90% of all hospital waste). | **Disposal in secured municipal landfills** or dump sites. |

---

### **Mnemonic for BMW Color Coding**
Here is a funny and foolproof way to remember what goes where during your clinical postings:
*   **Y**ellow = **Y**ucky! (Human body parts, blood, pus, expired drugs, and infectious lab cultures).
*   **R**ed = **R**ubber & **R**ecyclables! (Catheters, IV tubes, gloves, plastic syringes).
*   **W**hite = **W**eapons! (Sharp, translucent containers for needles, surgical blades, and scalpels).
*   **B**lue = **B**roken Glass & **B**ones of Steel! (Vials, ampoules, and metallic orthopedic implants).
*   **B**lack = **B**akwas! (General garbage, food wrappers, paper).

---

#### **2. Technologies for Treatment and Disposal**

The choice of disposal depends on the category of the waste. The most common methodologies include:

1.  **Incineration:**
    *   A high-temperature dry oxidation process (primary chamber at 800° ± 50°C; secondary chamber at 1050° ± 50°C). 
    *   It reduces organic/combustible waste volume and weight drastically (by 70-80%). 
    *   *Contraindications:* *Never* incinerate PVC/halogenated plastics, pressurized gas containers, reactive chemicals, or wastes high in heavy metals like mercury or cadmium.
2.  **Autoclaving / Steam Sterilization (Wet Thermal Treatment):**
    *   Exposure of shredded infectious waste to high-temperature and high-pressure steam (121°C or 135°C). Highly effective for red and blue category wastes.
3.  **Chemical Disinfection:**
    *   Primarily used for liquid wastes (blood, urine, stools, hospital sewage) and glass.
    *   Usually relies on **1% to 10% Sodium Hypochlorite** solution (with 30% residual chlorine) to kill pathogens.
4.  **Microwave Irradiation:**
    *   Uses frequencies around 2450 MHz. The water in the waste rapidly heats up, destroying infectious components via *heat conduction*.
5.  **Inertization:**
    *   Involves mixing biomedical waste with cement to prevent toxic substances from migrating into surface or groundwater.
    *   *Standard Mixture:* 65% pharmaceutical waste + 15% lime + 15% cement + 5% water.
6.  **Screw-Feed Technology:**
    *   A non-burn, dry thermal disinfection process where waste is shredded and heated in a rotating auger. Decreases waste volume by 80%.

---

#### **Clinical Relevance & Occupational Hazards**

*   **Needlestick Injuries:** Healthcare professionals and sanitation workers are at extreme risk for blood-borne pathogens. The "Big Three" transmitted via improper sharps disposal are **HIV, Hepatitis B Virus (HBV), and Hepatitis C Virus (HCV)**. 
*   **Blood Spills on the Ward:** If a patient's blood spills on the floor, you must *never* mop it up directly. It must be treated first with **1% Sodium Hypochlorite** solution for at least 20 minutes to demonstrate a $Log_{10} 4$ reduction efficiency for microorganisms before cleaning. 
*   **Universal Precautions:** All blood and visibly bloody body fluids must be treated as potentially infectious, mandating the use of Personal Protective Equipment (PPE) such as heavy-duty gloves, face shields, and masks when handling waste. PPE like face shields, hazmat suits, and nitrile gloves must be discarded in the **Red bag**.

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
