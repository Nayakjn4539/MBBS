---
status: pending
tags: []
subject: Pediatrics
topic: Infections And Infestations
up: 239
---

# Amebic Meningoencephalitis

*Please note that while the provided sources mention amebic meningoencephalitis and causative organisms such as Naegleria, Acanthamoeba, and Entamoeba histolytica, detailed information regarding their pathogenesis, clinical manifestations, diagnosis, and treatment is not fully covered in the provided sources and has been supplemented with independent medical knowledge. You may want to independently verify this information.*

### **Classification and Etiology**
Amebic meningoencephalitis is an infectious disease of the [[central nervous system]] caused by free-living or parasitic amoebae. It is broadly divided into three main clinical entities:
1. **Primary Amebic Meningoencephalitis (PAM)**: Caused by [[Naegleria fowleri]].
2. **Granulomatous Amebic Encephalitis (GAE)**: Caused by [[Acanthamoeba]] species and [[Balamuthia mandrillaris]].
3. **[[Entamoeba histolytica]] meningoencephalitis**: A rare systemic presentation of invasive amebiasis.

---

### **Primary Amebic Meningoencephalitis (PAM)**

#### **Epidemiology and Pathogenesis**
*   **Organism**: Naegleria fowleri (a free-living, thermophilic amoeba).
*   **Habitat**: Warm freshwater lakes, rivers, poorly chlorinated swimming pools, and hot springs.
*   **Route of Transmission**: Water containing the amoeba enters the nasal cavity, usually during swimming, diving, or nasal irrigation.
*   **Pathogenesis**: The amoeba attaches to the olfactory mucosa, penetrates the cribriform plate, and travels along the olfactory nerve to reach the brain parenchyma and meninges. This leads to severe, hemorrhagic necrotizing meningoencephalitis.

> [!warning] Diagram Alert
> Flowchart showing the route of Naegleria fowleri from the nasal cavity to the brain via the olfactory nerve and cribriform plate

#### **Clinical Features**
*   **Incubation Period**: 1 to 9 days after water exposure.
*   **Presentation**: Closely resembles acute bacterial meningitis.
    *   High-grade fever and severe frontal headache.
    *   Nausea and vomiting.
    *   Signs of meningeal irritation (nuchal rigidity, positive Kernig's and Brudzinski's signs).
    *   Altered sensorium, confusion, and seizures.
    *   Anosmia or altered smell/taste (an early sign due to olfactory nerve involvement).
*   **Progression**: Rapidly progresses to coma and death within a week due to raised intracranial pressure and brain herniation.

#### **Diagnosis**
*   **[[Cerebrospinal fluid]] (CSF) Analysis**:
    *   Appearance: Purulent or hemorrhagic.
    *   Cells: Markedly elevated polymorphonuclear leukocytes (neutrophils), mimicking bacterial infection.
    *   Protein: High.
    *   Glucose: Low to normal.
*   **Microscopy**: Direct visualization of motile trophozoites on a fresh, warm CSF wet mount. 
*   **PCR**: Specific DNA detection for *Naegleria fowleri* in the CSF.
*   **Imaging**: Non-specific; may show severe brain edema, meningeal enhancement, and obliteration of basilar cisterns.

#### **Treatment**
*   **Prognosis**: Extremely poor; the mortality rate is >95%.
*   **Pharmacotherapy**: Aggressive combination therapy is required immediately upon suspicion.
    *   [[Amphotericin B]] (intravenous and intrathecal).
    *   [[Miltefosine]] (an investigational anti-leishmanial drug that has shown efficacy in survivors).
    *   [[Azithromycin]], [[Fluconazole]], and [[Rifampin]].
    *   Management of raised intracranial pressure (e.g., mannitol, hyperventilation).

---

### **Granulomatous Amebic Encephalitis (GAE)**

#### **Epidemiology and Pathogenesis**
*   **Organisms**: Acanthamoeba species and Balamuthia mandrillaris.
*   **Host Profile**: Primarily affects immunocompromised patients (e.g., HIV/AIDS, organ transplant recipients, chronic steroid use), though *Balamuthia* can occasionally affect immunocompetent individuals.
*   **Route of Transmission**: Inhalation of cysts via the respiratory tract or direct entry through skin lesions.
*   **Pathogenesis**: Hematogenous spread from the lungs or skin to the central nervous system. Results in a chronic, granulomatous inflammatory response with focal tissue necrosis.

#### **Clinical Features**
*   **Onset**: Subacute or chronic (developing over weeks to months).
*   **Presentation**: Mimics a space-occupying lesion or chronic encephalitis.
    *   Headache, low-grade fever, and personality changes.
    *   Focal neurological deficits (hemiparesis, cranial nerve palsies, aphasia).
    *   Seizures and progressive altered mental status.
*   **Associated Lesions**: Often accompanied by chronic ulcerative skin lesions or amebic keratitis (especially with Acanthamoeba in contact lens wearers).

#### **Diagnosis**
*   **Imaging (CT/MRI)**: Multiple ring-enhancing brain lesions, edema, and space-occupying mass effects.
*   **CSF Analysis**: Lymphocytic pleocytosis, elevated protein, and normal or slightly low glucose. (Trophozoites are rarely seen in CSF).
*   **Definitive Diagnosis**: Brain biopsy showing trophozoites and cysts within necrotizing granulomas.
*   **Serology/PCR**: Specific assays for *Acanthamoeba* and *Balamuthia* from tissue samples.

#### **Treatment**
*   There is no established standard treatment, and the condition is frequently fatal.
*   **Combination Regimen**: Pentamidine, [[Sulfadiazine]], [[Flucytosine]], Fluconazole, [[Clarithromycin]], and Miltefosine.
*   Surgical excision of solitary lesions may be considered to reduce mass effect.

---

### **Entamoeba histolytica Meningoencephalitis**

*   **Etiology**: Entamoeba histolytica, an intestinal protozoan that primarily causes amebic dysentery and amebic liver abscess.
*   **Pathogenesis**: An exceedingly rare complication where trophozoites disseminate hematogenously from the primary site (colon or liver) to the brain.
*   **Clinical Features**: Sudden onset of neurological symptoms, seizures, and signs of increased intracranial pressure in a patient with a history of invasive amebiasis.
*   **Treatment**: Requires systemic tissue amebicides such as intravenous [[Metronidazole]] followed by a luminal agent (e.g., Antiamoebic Drugs or [[Paromomycin]]) to eradicate colonization.

---

### **Mnemonic**
To remember the amoebae causing CNS infections: **N.A.B.E.**
*   **N** - Naegleria fowleri (PAM - Acute)
*   **A** - Acanthamoeba (GAE - Chronic/Immunocompromised)
*   **B** - Balamuthia mandrillaris (GAE - Subacute/Chronic)
*   **E** - Entamoeba histolytica (Rare complication of amebiasis)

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
