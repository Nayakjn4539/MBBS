---
status: pending
tags: []
subject: Microbiology
topic: Cns
up: 477
---

# Acanthamoeba 1

### **Overview and Classification**
*   **Organism:** Acanthamoeba species are opportunistic, free-living amoebae found ubiquitously in soil, fresh water, and brackish water.
*   **Pathogenic Species:** Important species known to infect humans include *Acanthamoeba castellanii*, *Acanthamoeba culbertsoni*, *Acanthamoeba polyphaga*, and *Acanthamoeba astronyxis*.
*   **Target Organs:** Principally affects the [[central nervous system]] (CNS), skin, and the eyes.

### **Morphology**
*Acanthamoeba* exists in two morphological forms and notably lacks a flagellated stage.
*   **Trophozoite Stage:**
    *   **Size:** 15–25 µm.
    *   **Motility:** Characterized by the presence of spine-like or thorn-like pseudopodia known as **acanthopodia**.
    *   **Nucleus:** Single nucleus with a large, central karyosome and no peripheral chromatin.
*   **Cyst Stage:**
    *   **Size:** 10–25 µm.
    *   **Structure:** Thick, double-walled. Features a highly wrinkled outer layer (**ectocyst**) and a polygonal inner layer (**endocyst**).
    *   Unlike *Naegleria fowleri*, the cysts of *Acanthamoeba* can be found in both brain tissue and [[cerebrospinal fluid]] (CSF).

> [!warning] Diagram Alert
> Trophozoite of Acanthamoeba showing spiky acanthopodia and a double-walled cyst with a distinct wrinkled ectocyst

### **Pathogenesis and Transmission**
*   **Infective Form:** Both cysts and trophozoites can be infective.
*   **Modes of Transmission:**
    *   Inhalation of aerosols or dust containing cysts or trophozoites.
    *   Direct inoculation through broken skin or mucous membranes.
    *   Direct inoculation into the eye (frequently via contaminated contact lens solution).
*   **CNS Invasion:** The parasite spreads via the **hematogenous route** from a primary infection site (such as the respiratory tract or skin lesions) to the CNS, crossing the Blood-Brain Barrier.

### **Clinical Manifestations**
#### **1. Granulomatous Amoebic Encephalitis (GAE)**
*   **Target Population:** Primarily an opportunistic infection affecting immunocompromised individuals (e.g., patients with [[HIV  AIDS|HIV]]/[[AIDS]], organ transplant recipients, or those on chronic corticosteroid therapy).
*   **Course:** Subacute or chronic disease progression (evolving over weeks, months, or even years).
*   **Pathology:** Induces a granulomatous inflammatory response with multinucleated giant cells in the brain parenchyma. 
*   **Symptoms:** Headaches, altered mental status, seizures, focal neurological deficits, hemiparesis, and signs of increased intracranial pressure. The condition is frequently fatal.

#### **2. Extracerebral Manifestations**
*   **[[Acanthamoeba Keratitis]]:** Severe, painful corneal infection often seen in immunocompetent individuals. Strongly associated with **contact lens** use and [[Corneal Diseases#Corneal Trauma|corneal trauma]].
*   **Cutaneous Acanthamoebiasis:** Presents as chronic skin ulcers or nodules, primarily in immunocompromised hosts.

### **Laboratory Diagnosis**
A definitive diagnosis of GAE requires the demonstration of the parasite in clinical specimens.
*   **Specimens:** Cerebrospinal fluid (CSF), brain biopsy, corneal scrapings.
*   **CSF Analysis:** 
    *   Shows **lymphocytosis** (lymphocytic pleocytosis), which contrasts with the neutrophilia seen in *Naegleria* infections.
    *   Elevated CSF protein and normal to slightly decreased CSF glucose.
*   **Microscopy:**
    *   **Wet Mount:** Demonstration of motile trophozoites with acanthopodia and characteristic double-walled cysts. 
    *   **Staining:** Hematoxylin and Eosin stain (H&E), Giemsa stain, or Trichrome stain can be used on brain biopsy specimens. Both cysts and trophozoites can be visualized within the tissue.
*   **Culture:** Specimens are grown on a **non-nutrient agar** plate overlaid with a lawn of bacteria (e.g., *[[Escherichia coli]]*), which serves as a food source for the growing amoebae.
*   **Immunodiagnosis:** Indirect fluorescent antibody technique (IFAT) utilizing specific antisera can be used for tissue sections.
*   **Molecular Methods:** [[Molecular Diagnostics|Polymerase chain reaction]] (PCR) targeting specific amoebic genes offers high sensitivity and specificity.
*   **Imaging:** [[Computed Tomographyscan|Computed Tomography]] (CT) or [[Magnetic Resonance Imaging#Magnetic Resonance Imaging|Magnetic Resonance Imaging]] (MRI) of the brain may reveal multiple, focal, contrast-enhancing space-occupying lesions.

#### **Differentiation of Pathogenic Free-Living Amoebae**
| Feature | *Acanthamoeba species* | *[[Naegleria fowleri]]* |
| :--- | :--- | :--- |
| **Disease** | Granulomatous Amoebic Encephalitis (GAE) | [[Primary Amoebic Meningoencephalitis]] (PAM) |
| **Host Immunity** | Usually Immunocompromised | Usually Immunocompetent |
| **CNS Spread** | Hematogenous spread | Direct neural spread via olfactory nerve |
| **Clinical Course** | Subacute to chronic | Acute and fulminant |
| **Morphological Forms** | Trophozoite and Cyst (No flagellated form) | Trophozoite, Cyst, and Flagellated form |
| **Pseudopodia** | Spine-like (Acanthopodia) | Lobe-like (Lobopodia) |
| **CSF Cellularity** | Lymphocytosis | Neutrophilia |
| **Tissue Forms** | Both Cysts and Trophozoites present | Only Trophozoites (No cysts present) |

### **Treatment**
*   **Granulomatous Amoebic Encephalitis:** There is no established standard treatment, and the prognosis remains poor. Multi-drug combinations are generally utilized. Regimens may include agents like [[amphotericin B]], [[sulfadiazine]], [[ketoconazole]], [[fluconazole]], [[flucytosine]], and [[rifampicin]].
*   **Acanthamoeba Keratitis:** Managed with topical agents such as chlorhexidine, polyhexamethylene biguanide (PHMB), or propamidine isethionate.

**Mnemonic to remember *Acanthamoeba* Key Points:**
**ACANTH**
**A** - **A**canthopodia (Spike-like pseudopodia)
**C** - **C**ontact lens keratitis & **C**hronic course
**A** - **A**ltered mental status (Feature of GAE)
**N** - **N**on-nutrient agar culture
**T** - **T**hick double-walled cysts in Tissue
**H** - **H**ematogenous spread to CNS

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
