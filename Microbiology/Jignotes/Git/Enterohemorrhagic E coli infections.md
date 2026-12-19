---
status: pending
tags: []
subject: Microbiology
topic: Git
up: 508
---

# Enterohemorrhagic E coli infections

### Overview of Enterohemorrhagic Escherichia coli (EHEC)

Enterohemorrhagic Escherichia coli (EHEC) is a highly virulent, diarrheagenic subgroup of [[Escherichia coli]] that causes severe gastrointestinal and extraintestinal diseases. It is also widely referred to as Verocytotoxin-producing Escherichia coli (VTEC) because of the characteristic post-formed toxins it produces. 

### Etiology and Serotypes
*   **Most Common Strain:** The most frequently isolated and clinically significant serotype is O157:H7.
*   **Other Serotypes:** Several non-O157 serotypes also cause disease, including O26:H11, O6, O55, O91, O103, O111, and O113.

### Epidemiology and Transmission
*   **Reservoir:** The primary natural reservoir for EHEC is cattle.
*   **Mode of Transmission:** Infection primarily occurs via the ingestion of contaminated food or water. Common culprits include undercooked ground beef, unpasteurized [[milk]], and contaminated vegetables.

### Pathogenesis and Virulence Factors
EHEC pathogenesis relies on unique attachment mechanisms and the elaboration of potent cytotoxins.

**1. Attachment and Lesion Formation:**
EHEC binds to the [[intestinal mucosa]] of the large intestine and induces attaching and effacing lesions (A/E lesions). Unlike other dysentery-causing bacteria, this mucosal destruction occurs in the absence of significant mucosal invasion or cellular inflammation.

**2. Toxin Production:**
EHEC secretes Shiga-like toxins (Stx1 and Stx2), which are also called Verocytotoxins (VT1 and VT2) because of their cytotoxicity to Vero cell lines. 
*   **Structure:** The toxin consists of two subunits, an A (active) fragment and multiple B (binding) fragments.
*   **Mechanism of Action:** The B fragment binds to a specific receptor, globotriosyl ceramide (Gb3), located on the intestinal epithelium and endothelial cells. Once internalized, the active A fragment inhibits protein synthesis by blocking the 28S subunit of the 60S ribosome within the host cell.

> [!warning] Diagram Alert
> Pathogenesis and mechanism of action of Shiga-like toxin in Enterohemorrhagic E. coli targeting the 60S ribosome via Gb3 receptors

### Clinical Features
EHEC causes illnesses ranging from mild diarrhea to life-threatening systemic complications.
*   **Hemorrhagic colitis:** Patients typically present with severe, copious, bloody diarrhea (dysentery) and abdominal cramps. 
*   **[[Hemolytic Uremic Syndrome]] (HUS):** This is a severe, life-threatening complication that primarily affects children under 5 to 10 years of age. It is characterized by a classic clinical triad:
    1.  [[Acute renal failure]]
    2.  Microangiopathic hemolytic anemia
    3.  Thrombocytopenia

### Laboratory Diagnosis
Because E. coli is a normal commensal of the intestinal flora, identifying the specific EHEC disease-causing strains requires specialized culture and molecular techniques.

**1. Culture Media:**
*   **Sorbitol MacConkey agar:** Unlike most normal E. coli strains, EHEC ferments sorbitol very slowly or not at all. On this medium, EHEC appears as pale, colorless colonies.
*   **Rainbow agar:** EHEC O157 strains specifically appear as black colonies because they are negative for the enzyme beta-glucuronidase.

**2. Toxin and Antigen Detection:**
*   **Tissue Culture:** Demonstration of cytotoxicity in Vero cell lines remains the gold standard for detecting Verocytotoxin.
*   **Immunoassays:** Fecal toxin detection can be rapidly performed using [[Enzyme-Linked Immunosorbent Assay|ELISA]] or other rapid antigen tests.

**3. Molecular Methods:**
*   **[[Molecular Diagnostics|Polymerase chain reaction]] (PCR):** Highly sensitive and widely used to identify the specific genes encoding Stx1 and Stx2.

### Treatment and Management
Management of EHEC differs significantly from other bacterial gastrointestinal infections.
*   **Supportive Care:** The primary treatment is the maintenance of fluid and electrolyte balance.
*   **Contraindication:** Antibiotics should be strictly avoided. Antibiotic therapy can exacerbate symptoms by causing bacterial cell lysis, leading to a sudden, massive release of Shiga-like toxin into the circulation, which significantly increases the risk of developing Hemolytic Uremic Syndrome.

### Prevention
Public health measures are the most effective way to prevent EHEC outbreaks. 
*   Ensure thorough cooking of ground beef.
*   Strict pasteurization of milk.

---

**Mnemonic to Remember EHEC Characteristics:**
**EHEC**
**E**ating **H**amburger (undercooked ground beef is the classic source)
**E**licits **C**olitis (Hemorrhagic colitis) and HUS.

### Summary of Key Features

| Feature | Description |
| :--- | :--- |
| **Pathogen** | Enterohemorrhagic Escherichia coli |
| **Major Serotype** | O157:H7 |
| **Primary Toxin** | Verocytotoxin / Shiga-like toxin |
| **Target Receptor** | Globotriosyl ceramide (Gb3) |
| **Hallmark Complication** | Hemolytic Uremic Syndrome |
| **Diagnostic Media** | Sorbitol MacConkey agar (pale colonies) |
| **Treatment Note** | Do NOT give Antibiotics |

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
