---
status: pending
tags: []
subject: Microbiology
topic: Cvs
up: 498
---

# Babesiosis

### Etiology and Epidemiology
**Babesiosis** is an acute infectious disease of the blood caused by protozoan parasites of the genus **[[Babesia]]**. It is classified as a blood and tissue **sporozoa**. 
*   **Common species:** *Babesia microti*, *Babesia divergens*, and *Babesia duncani*.
*   **Geographic Distribution:** Highly endemic in the North Eastern United States (e.g., Nantucket Island, South Eastern Massachusetts) and parts of Europe. It is considered an emerging infectious disease globally, though currently not reported in India.

### Transmission
*   **Vector-borne:** Transmitted primarily by the bite of an infected **Ixodid tick** (hard tick). 
*   **[[Cross Matching and Principles of Blood Transfusion|Blood transfusion]]:** A potentially important mode of transmission, especially via unscreened blood bank supplies.
*   **Congenital:** Transplacental transmission from an infected mother to the fetus can occur, resulting in congenital babesiosis.

### Pathogenesis and Clinical Features
Once introduced into the human bloodstream, the parasite invades **[[Red Cells|erythrocytes]]** (red blood cells), utilizing them for reproduction and causing host cell lysis. Unlike the *[[Plasmodium]]* species (which cause malaria), *Babesia* lacks an exoerythrocytic (liver) phase. 

**Clinical Manifestations:**
The disease often presents as an influenza-like or malaria-like illness.
*   **General symptoms:** Fever, chills, and severe **myalgia**.
*   **Signs of Hemolysis:** The destruction of red blood cells leads to **hemolytic anemia**, **[[jaundice]]**, and **[[Chronic Liver Disease|hepatosplenomegaly]]**.
*   **Complications (Severe Disease):** Severe manifestations are particularly noted in elderly, splenectomized, or immunocompromised individuals.
    *   **Congestive heart failure** (CHF)
    *   **[[Acute respiratory distress syndrome]]** (ARDS)
    *   **[[Acute renal failure|Renal failure]]**

> **Mnemonic:** **B-A-B-E-S-I-A**
> **B**ite of Ixodid tick
> **A**nemia (Hemolytic)
> **B**lood transfusion transmission
> **E**rythrocyte invasion
> **S**plenomegaly
> **I**nfluenza-like symptoms
> **A**RDS & Acute renal failure (complications)

### Laboratory Diagnosis
Definitive diagnosis relies on the visualization of the parasite inside the RBCs or through molecular detection. 

1. **[[Myelophthisic Anemia#Peripheral Blood Smear|Peripheral blood smear]] microscopy (Gold Standard)**
   *   Both thick and thin blood smears stained with **Giemsa stain** or **Wright stain** are utilized.
   *   **Diagnostic finding:** The pathognomonic feature is the presence of two or four rings inside the RBCs arranged in a tetrad, commonly referred to as the **Maltese cross form**. The individual rings are often pear-shaped (pyriform).
   *   > [!warning] Diagram Alert
> peripheral blood smear showing pear-shaped ring forms and the characteristic maltese cross tetrad inside red blood cells

2. **Molecular Methods**
   *   **[[Molecular Diagnostics|Polymerase chain reaction]]** (PCR) targeting the 18S rRNA gene. Highly sensitive and extremely useful when parasitemia is too low to be detected by standard microscopy.

3. **Serology**
   *   Antibody detection via **indirect fluorescent antibody** (IFA) test.

4. **Animal Inoculation**
   *   Patient blood can be inoculated intraperitoneally into **golden hamsters**. After 2–4 weeks, the hamster’s blood smears are examined weekly. Though highly sensitive and specific, this method is cumbersome and mostly reserved for research.

#### Differential Diagnosis: Babesia vs. Plasmodium falciparum
*Babesia* ring forms can be easily confused with the multiple ring forms seen in *[[Malaria|Plasmodium falciparum]]*. Microscopic differentiation is crucial for proper treatment.

| Feature | *Babesia* species | *Plasmodium falciparum* |
| :--- | :--- | :--- |
| **Pigment** | Absent (no hemozoin) | Present (black pigment / Maurer's clefts) |
| **Gametocytes** | Absent | Present (Crescent/banana-shaped) |
| **Intracellular Rings** | Pear-shaped, **Maltese cross form** (tetrads) | Multiple rings, accole forms |

### Treatment
The choice of antimicrobial therapy depends on the severity of the illness and the specific *Babesia* species involved. 

| Clinical Scenario | Recommended Treatment Regimen |
| :--- | :--- |
| **Mild *Babesia microti* illness** | Oral **[[atovaquone]]** + Oral **[[azithromycin]]** (for 7–10 days) |
| **Severe *Babesia microti* illness** | Intravenous (IV) **[[clindamycin]]** + Oral **[[quinine]]** (for 7–10 days). Consider blood transfusion if required. |
| **Other *Babesia* infections** (*B. divergens*, *B. duncani*) | Immediate complete RBC **[[Neonatal Jaundice#Exchange Transfusion\|exchange transfusion]]**, followed by IV **clindamycin** + Oral **quinine** (for 7–10 days). |

> **Mnemonic:** For mild Babesiosis, treat from **A to Z** 
> **A**tovaquone + a**Z**ithromycin.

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
