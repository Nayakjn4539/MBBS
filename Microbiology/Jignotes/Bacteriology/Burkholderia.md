---
status: pending
tags: []
subject: Microbiology
topic: Bacteriology
up: 154
---
# Burkholderia

### Burkholderia pseudomallei

**[[Burkholderia|Burkholderia pseudomallei]]** is an environmental saprophyte (found in soil and water) and the causative agent of **melioidosis**, a severe systemic disease primarily endemic to South-East Asia. 

#### Transmission and Pathogenesis
*   **Mode of Transmission:** Infection in humans and animals (rats, rabbits, guinea pigs) occurs via direct **inoculation** through skin abrasions, **inhalation**, or **ingestion**. Person-to-person transmission is extremely rare.
*   **Virulence Factors:**
    *   **Polysaccharide capsule**
    *   **Type III secretion system**
    *   **Lipopolysaccharide** (LPS)
    *   Intracellular survival features (e.g., accumulation of **poly-B-hydroxy-butyrate**)
    *   Lethal and necrotizing **[[Mechanisms of Bacterial Injury#Exotoxins|exotoxins]]**
*   **Clinical Presentation:** Ranges from asymptomatic infection to acute **[[Sepsis|septicemia]]**, subacute typhoid-like illness, or chronic **[[pneumonia]]** with hemoptysis (resembling [[tuberculosis]]). Chronic forms can present with localized **caseous necrosis** or **suppurative lesions**.

#### Laboratory Diagnosis
*   **Microscopy:** Gram stain of sputum, pus, or urine reveals **[[Bacterial Classification#Gram-Negative Bacilli|gram-negative bacilli]]** that typically exhibit a **bipolar staining** or **safety pin appearance**. This is best appreciated using **methylene blue stain**.
*   **Culture:** Obligate aerobe. Forms rough and corrugated colonies on routine media like **blood agar** and **MacConkey agar**. 
*   **Selective Media:** **Ashdown's medium** is highly selective, producing characteristic wrinkled purple colonies.
*   **Biochemical Reactions:** 
    *   **[[Biochemical Tests for bacterial Identification#Oxidase Test|Oxidase test]]**: Positive
    *   **Gelatin liquefaction**: Positive
    *   **Arginine utilization**: Positive
*   **Other Tests:** **Latex agglutination test** can confirm culture isolates using specific antisera.

> [!warning] Diagram Alert
> microscopic view of burkholderia pseudomallei demonstrating safety pin appearance with bipolar staining

#### Treatment
The treatment protocol for **melioidosis** involves two phases:
1.  **Intensive Phase (2 weeks):** Intravenous **ceftazidime** or a **[[carbapenem]]** (e.g., **[[meropenem]]**).
2.  **Maintenance Phase (12-20 weeks):** Oral **[[cotrimoxazole]]** to eradicate the bacilli and prevent relapse.

---

### Burkholderia mallei

**[[Burkholderia#Burkholderia mallei|Burkholderia mallei]]** is a strict zoonotic pathogen (not an environmental organism) strictly transmitted from infected equines (horses, mules, asses) to humans.

#### Pathogenesis and Clinical Features
*   **Animal Disease:** Causes **glanders** (nasal discharge and ulcers in the nasal septum) and **farcy** (skin lesions and lymph node involvement) in horses.
*   **Human Infection:** High fatality rate.
    *   *Inoculation:* Local skin nodules and **[[lymphadenitis]]**.
    *   *Inhalation:* **Pneumonia**, tracheal ulceration, and **sepsis**.

#### Laboratory Diagnosis
*   **Microscopy:** Gram-negative beaded bacilli in purulent discharge. 
*   **Animal Pathogenicity:** **Strauss reaction** is positive (intraperitoneal inoculation into male **guinea pigs** causes significant testicular swelling).

*Mnemonic:* 
To remember the unique negative traits of *B. mallei* compared to *B. pseudomallei*, use the **3 M's of Mallei**:
*   **M**inus **M**otility (Non-motile)
*   **M**inus **M**acConkey (Does not grow on MacConkey agar)
*   **M**inus Oxidase (Oxidase negative)

---

### Burkholderia cepacia (Burkholderia cepacia complex)

**Burkholderia cepacia** is an environmental saprophyte and a notable opportunistic pathogen, frequently implicated in **[[nosocomial infections]]**. 

#### Pathogenesis
*   **High-Risk Groups:** Particularly dangerous for patients with **[[cystic fibrosis]]**, leading to fatal **necrotizing pneumonia** (often referred to as **cepacia syndrome**).
*   **Environmental Persistence:** Highly resistant to many antibiotics and can survive in distilled water for up to a year. It frequently contaminates hospital antiseptic solutions (e.g., **chlorhexidine**, **[[cetrimide]]**) and intravenous fluids.

#### Laboratory Diagnosis
*   **Morphology:** Slender **gram-negative bacillus**, motile via **multitrichous flagella**. Stains irregularly due to intracellular **poly-B-hydroxy-butyrate** granules.
*   **Culture:** Aerobic, grows optimally at 25-35°C on ordinary **nutrient agar**. 
    *   Does *not* grow on **Deoxycholate citrate agar** (DCA).
    *   Produces a reddish-purple, non-diffusible phenazine pigment upon prolonged incubation.

#### Treatment
Intrinsically resistant to numerous antimicrobial agents. Treatment must be tailored according to sensitivity reports, but effective options typically include **cotrimoxazole**, **meropenem**, and **[[doxycycline]]**.

---

### Comparison of Clinically Important Burkholderia Species

| Feature | Burkholderia pseudomallei | Burkholderia mallei | Burkholderia cepacia |
| :--- | :--- | :--- | :--- |
| **Disease/Syndrome** | Melioidosis | Glanders / Farcy | Nosocomial infections, Cepacia syndrome |
| **Primary Reservoir** | Soil, water, rodents | Horses, mules, asses | Soil, water, hospital equipment |
| **Motility** | Motile | Non-motile | Motile (Multitrichous) |
| **Oxidase Test** | Positive | Negative | Positive |
| **Growth at 42°C** | Yes | No | Variable |
| **Growth on MacConkey Agar** | Yes | No | Yes (most strains) |
| **Pigment Production** | Wrinkled purple (on Ashdown's) | None | Reddish-purple phenazine pigment |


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
