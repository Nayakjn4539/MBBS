---
status: pending
tags: []
subject: Microbiology
topic: Virology
up: 218
---

# Bunyavirus

### Classification and Morphology of Bunyaviridae

The family Bunyaviridae comprises a large and diverse group of viruses. While the majority are transmitted by arthropod vectors ([[arboviruses]]), one major genus is transmitted by rodents (roboviruses).

**Structural and Genomic Characteristics:**

- **Viral Genome:** Consists of single-stranded, negative-sense RNA (ssRNA).
- **Segmentation:** The genome is divided into exactly **three segments** (Large, Medium, and Small). This segmented nature allows for genetic reassortment when two different viruses infect the same host cell.
- **Capsid Symmetry:** Features a helical nucleocapsid.
- **Envelope:** It is an enveloped virus deriving its lipid bilayer from the host cells Golgi apparatus. The envelope contains two characteristic glycoprotein spikes (G1 glycoprotein and G2 glycoprotein).
- **Shape and Size:** Spherical and pleomorphic, typically measuring 80-120 nm in diameter.
- **Replication Site:** Unlike some other RNA viruses, replication occurs entirely within the [[cytoplasm]] of the host cell.

> [!warning] Diagram Alert
> structure of a bunyavirus virion showing three segmented negative-sense rna strands surrounded by a lipid envelope with projecting glycoprotein spikes

---

### Major Genera and Clinical Syndromes

The family is divided into several genera of medical importance. They differ primarily in their vectors, animal reservoirs, and the clinical diseases they cause in humans.

| Genus             | Important Viruses                                                | Vector / Transmission                          | Primary Clinical Disease                                                                  |
| :---------------- | :--------------------------------------------------------------- | :--------------------------------------------- | :---------------------------------------------------------------------------------------- |
| **_Bunyavirus_**  | La Crosse encephalitis virus, California encephalitis virus | Mosquitoes (_Aedes_ species)                   | [[Acute Bacterial Meningitis\|Meningoencephalitis]], Aseptic meningitis               |
| **_Hantavirus_**  | Hantaan virus, Sin Nombre virus                             | Inhalation of aerosolized rodent excreta      | Hemorrhagic fever with renal syndrome (HFRS), Hantavirus pulmonary syndrome (HPS) |
| **_Nairovirus_**  | Crimean-Congo hemorrhagic fever virus (CCHF)                    | Ticks (_Hyalomma_ species)                     | Severe [[viral hemorrhagic fever]]                                                        |
| **_Phlebovirus_** | Rift Valley fever virus                                         | Mosquitoes, contact with infected animal blood | Febrile illness, myalgia, rarely hemorrhagic fever                                   |

#### 1. Genus Hantavirus

Unlike other members of the family, _Hantavirus_ species do not require an arthropod vector. They are maintained in rodent populations.

- **Transmission:** Humans are infected via the inhalation of aerosols formed from dried `rodent urine, feces, or saliva.
- **Hemorrhagic Fever with Renal Syndrome (HFRS):** Primarily caused by the `Hantaan virus` and Seoul virus in Asia and Europe. Characterized by high fever, hemorrhage, and [[acute kidney injury]].
- **Hantavirus Pulmonary Syndrome (HPS):** Primarily caused by the `Sin Nombre virus` in the Americas (associated with the deer mouse). Characterized by a rapidly progressing non-cardiogenic pulmonary edema, severe respiratory distress, and a high mortality rate.

#### 2. Genus Nairovirus

- **Crimean-Congo Hemorrhagic Fever (CCHF):** A severe zoonosis endemic to Africa, the Middle East, Eastern Europe, and Asia.
- **Transmission:** Transmitted primarily by the bite of infected Ixodid ticks (hard ticks), particularly of the genus _Hyalomma_, or through direct contact with the blood or tissues of infected livestock.
- **Clinical Features:** Patients present with rapid onset of fever, myalgia, and severe hemorrhagic manifestations (e.g., petechiae, [[Vitamin K|epistaxis]], [[Upper GI bleeding|gastrointestinal bleeding]]).

#### 3. Genus Bunyavirus (California Encephalitis Complex)

- **La Crosse Virus:** The most significant pathogen in this group in the United States.
- **Transmission:** Transmitted by the bite of the Aedes triseriatus mosquito. Small woodland mammals act as the reservoir host.
- **Clinical Features:** Often asymptomatic, but can cause acute encephalitis or aseptic meningitis, predominantly in school-aged children.

#### 4. Genus Phlebovirus

- **Rift Valley Fever:** Endemic to Sub-Saharan Africa and Egypt.
- **Transmission:** Transmitted by Aedes mosquitoes. Humans can also be infected by handling tissue from infected livestock (sheep, cattle).
- **Clinical Features:** Usually a self-limiting influenza-like illness, but a small percentage of patients develop severe complications such as meningoencephalitis, vision loss, or hemorrhagic fever.

---

### Mnemonic for Segmented RNA Viruses

To remember which clinically important RNA viruses have a segmented genome, use the mnemonic **BOAR**:

- **B** - `Bunyaviridae` (3 segments)
- **O** - `Orthomyxoviridae (8 segments)
- **A** - `Arenaviridae (2 segments)
- **R** - `Reoviridae (10-12 segments, double-stranded)

---

### Laboratory Diagnosis

Diagnosing a Bunyavirus infection relies heavily on clinical suspicion linked to epidemiologic exposure (e.g., tick bites, rodent exposure), confirmed by laboratory testing.

- **Serology (Most Common):** Detection of virus-specific `IgM antibodies or a four-fold rise in `IgG antibodies using an [[Enzyme-linked immunosorbent assay]] (ELISA).
- **Molecular Methods:** `Reverse transcription polymerase chain reaction ([[Dengue|RT-PCR]]) is highly sensitive and specific for detecting `viral RNA in blood, serum, or tissue samples during the acute phase of the illness.
- **Viral Isolation:** Culturing the virus is difficult, dangerous, and rarely performed in routine settings. Viruses like CCHF require a Biosafety Level 4 (`BSL-4) laboratory due to the extreme risk of laboratory-acquired infection.

---

### Treatment and Prevention

- **Treatment:** Generally supportive, focusing on maintaining `hemodynamic stability, fluid and electrolyte balance, and providing respiratory support (especially critical for `Hantavirus pulmonary syndrome`).
- **Antiviral Therapy:** [[Ribavirin]] (an antiviral drug) has shown efficacy in reducing mortality in some Bunyavirus infections, most notably `Crimean-Congo hemorrhagic fever and HFRS. It is generally not effective for HPS.
- **Prevention:**
  - **Vector Control:** Use of insect repellents, wearing protective clothing, and eliminating mosquito breeding sites.
  - **Rodent Control:** Sealing homes against rodents and safely cleaning up rodent droppings using disinfectants (avoiding sweeping or vacuuming that aerosolizes the virus).
  - **Vaccines:** There are currently no FDA-approved human vaccines for the majority of Bunyaviridae, though some veterinary vaccines (like for Rift Valley fever) are used in endemic regions to control the animal reservoir.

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
