---
status: pending
tags: []
subject: Microbiology
topic: Introduction To Virology
up: 169
---

# Morphology of Virus

A complete, fully formed, and infectious viral particle is called a virion. Viruses lack proper cellular organization, meaning they do not possess a cell wall, cell membrane, or cellular organelles such as ribosomes or mitochondria. 

#### 1. Size and Shape
*   **Size:** Most viruses of medical importance are incredibly small, ranging from **20 to 300 nm** in diameter. Because of their minute size, they can easily pass through bacterial filters and can only be visualized using an [[electron microscope]].
*   **Shape:** Viruses exhibit significant morphological diversity. For instance, the [[rabies virus]] is bullet-shaped, the poxvirus is brick-shaped, and the [[adenovirus]] resembles a space vehicle.

> [!warning] Diagram Alert
> schematic representation of enveloped and non-enveloped viruses showing nucleic acid capsid and envelope spikes

#### 2. Components of a Virion
The core structure of a virus consists of [[Nucleic Acids|nucleic acid]] encased within a protective protein coat called a capsid. Many viruses possess an additional outer lipid layer known as a [[HIV infection of T cell#Viral Envelope|viral envelope]].

##### A. Viral Genome (Nucleic Acid)
*   A virus contains *either* [[DNA]] or RNA, but never both simultaneously.
*   The genetic material can be single-stranded (ss) or double-stranded (ds), and it can exist in linear or circular configurations.

##### B. Capsid
*   The capsid is the rigid protein shell surrounding the central nucleic acid core.
*   The integrated structure of the nucleic acid and its surrounding capsid is collectively referred to as the nucleocapsid.
*   The capsid is constructed from smaller, repeating protein subunits known as capsomeres.
*   **Functions of the Capsid:**
    *   Protects the delicate viral genome from environmental destruction by nucleases.
    *   In non-enveloped viruses, it directly mediates attachment to specific host cell receptors.
    *   It is highly antigenic and acts as the primary determinant of the virus's antigenic specificity.

##### C. Viral Envelope
*   Certain viruses are wrapped in a lipoprotein membrane termed the viral envelope.
*   **Origin:** The lipid portion is acquired from the host cell membrane (or nuclear membrane/Golgi apparatus) during a process called viral budding.
*   **Proteins:** The protein and glycoprotein components are encoded by the virus and project from the surface as target-seeking spikes called peplomers.
    *   *Function of Peplomers:* They recognize and bind to specific host cell receptors, facilitating viral entry. They are also highly immunogenic (e.g., the hemagglutinin and neuraminidase spikes seen in the [[influenza virus]]).
*   Viruses that lack this lipid envelope are referred to as **naked viruses** or **non-enveloped viruses**.

#### 3. Viral Symmetry
The geometric arrangement of capsomeres around the viral nucleic acid determines the structural symmetry of the virus. There are three primary types of symmetry:

> [!warning] Diagram Alert
> representation of icosahedral helical and complex viral symmetry

1.  **Icosahedral symmetry (Cubical):**
    *   The capsomeres are arranged to form an icosahedron (a polyhedron with 20 equilateral triangular facets and 12 vertices).
    *   Produces a rigid, spherical-appearing structure.
    *   *Examples:* All Oncogenic DNA Virus (except the poxvirus) and many RNA viruses (e.g., picornavirus, adenovirus).
2.  **Helical symmetry:**
    *   The capsomeres are coiled in a continuous helix or spiral around the central nucleic acid, forming a tube-like or rod-like structure.
    *   Produces highly flexible viruses.
    *   *Examples:* All medically important human viruses with helical symmetry are enveloped RNA viruses (e.g., orthomyxoviruses, rhabdoviruses, paramyxoviruses).
3.  **Complex symmetry:**
    *   Viruses that do not fit strictly into either icosahedral or helical categories.
    *   *Examples:* Poxvirus (highly complex, brick-shaped structure with surface ridges).

#### 4. Comparison: Enveloped vs. Non-Enveloped Viruses

| Feature | Enveloped Viruses | Non-enveloped Viruses (Naked) |
| :--- | :--- | :--- |
| **Outer Boundary** | Viral envelope (lipoprotein) | Capsid (protein) |
| **Susceptibility to Heat/Detergents** | Highly sensitive (lipid solvents like ether and alcohol disrupt them) | Highly resistant (can easily survive harsh conditions, including the GI tract) |
| **Shape** | Often highly pleomorphic (variable sizes and shapes) | Usually rigidly icosahedral |
| **Transmission Route** | Respiratory droplets, parenteral, sexual contact | Primarily fecal-oral (due to environmental and gastric stability) |
| **Examples (DNA)** | Herpesvirus, Hepadnavirus, Poxvirus | Parvovirus, Adenovirus, Papillomavirus, [[Polyomavirus]] |
| **Examples (RNA)** | Influenza virus, Rabies virus, [[HIV  AIDS\|HIV]], [[Hepatitis C\|HCV]] | Picornavirus, Hepatitis A virus, Norovirus |

*Mnemonic for Naked (Non-Enveloped) DNA Viruses:* **PAP** smear is Naked!
*   **P** - Parvovirus
*   **A** - Adenovirus
*   **P** - Papovavirus (historically includes Papillomavirus and Polyomavirus)

*Mnemonic for Naked (Non-Enveloped) RNA Viruses:* **Pico** & **Cali** went to **Hepe** Naked!
*   **Pico** - Picornavirus (e.g., Polio, Rhinovirus)
*   **Cali** - Calicivirus (e.g., Norovirus)
*   **Hepe** - Hepevirus (Hepatitis E) & Hepatovirus (Hepatitis A)

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
