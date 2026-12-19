---
status: pending
tags: []
subject: Pathology
topic: Central Nervous System
up: 1048
---

# Fungal Meningoencephalitis

### Overview and Pathogenesis
Fungal meningoencephalitis refers to the infection and inflammation of the meninges and the underlying brain parenchyma caused by fungal organisms. It is predominantly seen as an opportunistic infection in immunocompromised or debilitated individuals (e.g., patients with [[AIDS]], malignancies, or those on immunosuppressive therapies), though it can occasionally affect immunocompetent hosts.

*   **Mode of Entry:** Most commonly occurs secondary to **hematogenous dissemination** from a primary pulmonary lesion.
*   **Direct Extension:** Can also occur via direct local extension from adjacent structures, such as the nasal sinuses (classically seen in rhinocerebral mucormycosis).

*Mnemonic to remember the common fungal agents involving the CNS:* 
**C-MAC** 
*   **C**ryptococcus / **C**andida / **C**occidioides
*   **M**ucorales (Mucor/Rhizopus)
*   **A**spergillus

> [!warning] Diagram Alert
> Microscopic morphology comparing Cryptococcus (encapsulated yeast), Mucor (broad non-septate hyphae), and Aspergillus (septate acute-angle hyphae) in brain tissue

---

### [[Cerebrospinal Fluid]] (CSF) Profile in Fungal Meningitis
The diagnosis of fungal meningitis relies heavily on the analysis of cerebrospinal fluid obtained via [[lumbar puncture]]. The fluid often appears clear or slightly turbid and may form a fibrin web upon standing. 

| Feature | Normal CSF | Fungal Meningitis |
| :--- | :--- | :--- |
| **Gross Appearance** | Clear, colorless | Clear, cloudy, or slightly turbid |
| **CSF Pressure** | 60–150 mm water | Elevated (>300 mm water) |
| **Cell Count (Pleocytosis)** | 0–4 lymphocytes/μl | 100–1000 cells/μl (Predominantly [[lymphocytes]] and [[macrophages]]) |
| **Protein** | 15–45 mg/dL | Raised (45–300 mg/dL) |
| **Glucose** | 50–80 mg/dL | Reduced (10–45 mg/dL) |
| **Microbiology** | Sterile | Pathogens present (culture or special stains) |

---

### Major Etiological Agents 

#### 1. [[Cryptococcus neoformans]] (Cryptococcal Meningitis)
This is the most common cause of fungal meningitis, particularly in patients with severe immunodeficiency (e.g., [[HIV  AIDS|HIV/AIDS]]).
*   **Gross Pathology:** The exudate in the subarachnoid space is characteristically scanty, translucent, and gelatinous. 
*   **Brain Parenchyma:** Gelatinous masses of fungi expand the Virchow-Robin spaces (perivascular spaces) within the cortical gray matter and basal nuclei, producing highly characteristic **soap-bubble lesions**.
*   **Microscopy:** 
    *   *Immunocompromised Hosts:* Organisms may evoke virtually no inflammatory reaction.
    *   *Immunocompetent Hosts:* Induces a chronic granulomatous reaction composed of macrophages, lymphocytes, and foreign body giant cells. 
*   **Diagnostic Identification:**
    *   **India ink preparation:** Shows spherical, budding yeast forms (2–10 μm) surrounded by a large, thick, unstained polysaccharide capsule appearing as a prominent halo.
    *   **Mucicarmine stain:** Specifically stains the fungal capsule bright red/pink.

#### 2. Mucormycotina ([[Mucormycosis]] / [[Zygomycosis]])
Opportunistic infection caused by environmental fungi including *Mucor*, *Rhizopus*, and *Cunninghamella*.
*   **Predisposing Factors:** [[Diabetes mellitus]] (especially with [[Metabolic Acidosis|ketoacidosis]]), [[neutropenia]], corticosteroid therapy, and iron overload.
*   **Pathogenesis:** Spores are inhaled into the nasal sinuses. In susceptible individuals, the fungus spreads locally from the sinuses directly to the orbit and brain, causing **rhinocerebral mucormycosis**.
*   **Gross/Clinical Features:** Highly destructive local [[tissue necrosis]]. Meningoencephalitis is frequently complicated by cerebral infarctions.
*   **Microscopy:** Fungi are highly **angioinvasive** (invade arterial walls), inducing [[thrombosis]] and subsequent [[infarction]]. They appear as broad, irregular, **nonseptate hyphae** (6–50 μm in width) with frequent **right-angle branching**.

#### 3. [[Aspergillus]] species
*   **Pathogenesis:** Reaches the brain via hematogenous dissemination, usually from primary pulmonary lesions in immunosuppressed patients.
*   **Gross/Clinical Features:** Like Mucor, *Aspergillus* has a strong tendency to invade [[blood vessels]] (angioinvasive). This superimposes areas of hemorrhage and infarction on the necrotizing inflammatory tissue, sometimes forming demarcated "target lesions".
*   **Microscopy:** Shows **septate filaments** (5–10 μm thick) branching at **acute angles** (approximately 40 to 45 degrees).

#### 4. [[Candida albicans]]
*   Normal commensal flora that breaches mucosal barriers in immunosuppressed or debilitated patients.
*   **Pathology:** Frequently causes widely disseminated disease resulting in the formation of microabscesses in the brain.
*   **Microscopy:** Readily identified in tissue sections or wet mounts as oval budding yeast forms and pseudohyphae.

#### 5. Coccidioides immitis
*   Causes [[Coccidioidomycosis]], typically acquired via inhalation.
*   **Pathology:** Disseminates to the meninges causing granulomatous inflammation and [[abscesses]]. 
*   **Microscopy:** Appears as thick-walled spherules containing multiple endospores.

---

### Clinical Features
The clinical presentation can range from acute/fulminant to indolent (lasting months to years). Common manifestations include:
*   Severe headache
*   Confusion and altered mentation
*   Malaise and fatigue
*   Vomiting
*   Signs of meningeal irritation (e.g., nuchal rigidity)
*   Focal neurological deficits (due to cerebral infarction from angioinvasive fungi or space-occupying granulomas/abscesses)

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
