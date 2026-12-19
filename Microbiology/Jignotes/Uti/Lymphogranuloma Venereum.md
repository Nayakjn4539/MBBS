---
status: pending
tags: []
subject: Microbiology
topic: Uti
up: 600
---


# Lymphogranuloma Venereum (LGV)

### Etiology and Microbiology
Lymphogranuloma venereum (LGV) is an invasive, systemic Sexually Transmitted Disease (STD) caused by specific serotypes of the obligate intracellular bacterium **[[Chlamydia trachomatis]]**. 

*   **Causative Serotypes:** Chlamydia trachomatis serovars **L1, L2, and L3**. 
*   **Microbiology:** As an obligate intracellular parasite, it depends on the host cell for [[Adenosine triphosphate]] (ATP) and Nicotinamide adenine dinucleotide (NAD+). 
*   **Life Cycle Forms:**
    1.  **Elementary body (EB):** The extracellular, metabolically inert, and *infectious* form. It attaches to host cell receptors and enters via phagocytosis.
    2.  **Reticulate body (RB):** The intracellular, metabolically active, and *reproductive* form. It divides by binary fission inside a host cell vacuole, forming an Inclusion body before condensing back into EBs to be released via cell lysis.

### Clinical Manifestations
The pathogenesis of LGV is characterized by lymphatic tissue invasion. The clinical progression typically occurs in distinct stages:

**1. First Stage (Primary Lesion)**
*   **Incubation Period:** 3 days to 6 weeks.
*   **Presentation:** Development of a **painless papule, vesicle, or ulcer** on the genitalia (penis or vulva). 
*   **Course:** The primary lesion is often small, transient, and heals spontaneously, meaning it frequently goes unnoticed by the patient.

**2. Second Stage (Lymphatic Stage)**
*   **Presentation:** Inguinal [[Lymph nodes]] become significantly enlarged, soft, and tender. These swollen lymph node masses are known as **Buboes**.
*   **Complications:** The Buboes may undergo necrosis, break down, and rupture, leading to the formation of discharging Chronic fistulae (sinus tracts).
*   **Systemic Symptoms:** Commonly accompanied by fever, headache, myalgia, and generalized malaise.
*   **Other Sites:** Can also present as [[Proctitis]] (inflammation of the rectum), especially in individuals engaging in receptive anal intercourse.

> [!warning] Diagram Alert
> Flowchart depicting the clinical progression of Lymphogranuloma Venereum from primary painless genital ulcer to the development of secondary painful suppurative inguinal buboes and chronic fistulae

### Differential Diagnosis of Genital Ulcer Diseases
It is crucial to differentiate LGV from other common Genital Ulcerative Diseases based on the clinical characteristics of the ulcer and the associated lymphadenopathy.

| Disease | Etiological Agent | Ulcer Characteristics | Lymphadenopathy (Bubo) |
| :--- | :--- | :--- | :--- |
| **Lymphogranuloma Venereum** | *Chlamydia trachomatis* (L1-L3) | **Painless** | **Painful** (suppurative) |
| **[[Syphilis]]** | *[[Treponema pallidum]]* | **Painless** (Chancre) | **Painless** |
| **[[Chancroid]]** | *[[Haemophilus ducreyi]]* | **Painful** | **Painful** |
| **[[Donovanosis]]** | *[[Granuloma Inguinale\|Klebsiella granulomatis]]* | **Painless** (beefy red) | **Pseudobuboes** (subcutaneous nodules) |

### Laboratory Diagnosis
Because the pathogen cannot be grown on standard artificial culture media, specialized techniques are required.

*   **Specimen Collection:** Endocervical swab, Urethral swab, or pus aspirated from a Bubo. 
*   **Direct Microscopy:**
    *   *Gram stain* is generally ineffective as the organism lacks a classic peptidoglycan cell wall.
    *   *Iodine stain* or *Giemsa stain* can be used to visualize intracellular [[Pathogenesis of Viral Infections#Inclusion Bodies|Inclusion bodies]]. In *C. trachomatis*, the inclusion bodies contain a glycogen-like matrix that stains brown with iodine.
    *   *Direct immunofluorescence (DIF)* using monoclonal antibodies against Outer membrane proteins is highly specific.
*   **Antigen Detection:** [[Enzyme-linked immunosorbent assay]] (ELISA) is available to detect chlamydial lipopolysaccharide antigens.
*   **Molecular Methods:** Nucleic acid amplification tests (NAATs) and [[Molecular Diagnostics|Polymerase chain reaction]] (PCR) are the most sensitive and specific diagnostic tools. Multiplex PCR panels can simultaneously test for LGV, syphilis, and chancroid from a single genital ulcer swab.
*   **Culture:** Being an energy parasite, it requires living cells. It can be cultivated in specialized cell lines such as the **McCoy cell line**.

### Treatment
Since the organism synthesizes its own proteins but lacks a typical peptidoglycan wall, it is susceptible to antibiotics that inhibit protein synthesis rather than cell wall inhibitors (like penicillins).

*   **Primary Drugs of Choice:** **[[Doxycycline]]** or **[[Erythromycin]]** (administered for an extended course, usually 21 days for LGV).
*   **Alternative:** **[[Azithromycin]]**.
*   **Surgical Management:** A fluctuant Bubo may require needle aspiration (through intact skin) to prevent spontaneous rupture and subsequent fistula formation.

> **Mnemonic for LGV characteristics:**
> **L** - **L**1, **L**2, **L**3 serotypes
> **G** - **G**roin nodes are **G**igantic (Buboes)
> **V** - **V**esicle/ulcer that is painless and Vanishes quickly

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
