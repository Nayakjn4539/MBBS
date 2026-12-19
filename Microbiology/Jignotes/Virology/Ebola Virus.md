---
status: pending
tags: []
subject: Microbiology
topic: Virology
up: 226
---

# Ebola Virus

### Classification and Morphology

*   **Family:** Filoviridae.
*   **Genome:** Contains a non-segmented, single-stranded, negative-sense RNA. 
*   **Symmetry:** Helical nucleocapsid.
*   **Structure:** They are enveloped, pleomorphic viruses that classically appear as long, filamentous particles and may sometimes be branched. 
*   **Size:** Approximately 80 x 1000 nm.

> [!warning] Diagram Alert
> Morphology of Ebola virus showing a pleomorphic, enveloped, filamentous structure with a helical nucleocapsid

### Species and Subtypes
There are four stable subtypes (or species) of the Ebola virus, which differ from each other by up to 40% of their nucleotide sequences. These species are epidemiologically significant:
1.  **Zaire:** The species responsible for the massive 2014 West African outbreak.
2.  **Sudan**
3.  **Reston**
4.  **Ivory Coast**

*Mnemonic to remember the Ebola Subtypes:* **"Z-SIR"** (Like "Yes Sir!" but with a Z)
*   **Z**aire
*   **S**udan
*   **I**vory Coast
*   **R**eston

### Epidemiology and Transmission

*   **History:** The Ebola virus disease in humans first appeared in 1976 during two simultaneous outbreaks in Sudan and the Democratic Republic of Congo. The latter occurred near the Ebola River, giving the virus its name.
*   **Reservoir:** The exact natural reservoir is still unknown, but it is strongly suspected to be fruit bats or primates (such as chimpanzees, gorillas, apes, and monkeys).
*   **Zoonotic Transmission:** The virus is initially introduced into the human population through close contact with the blood, secretions, organs, or other body fluids of infected animals.
*   **Human-to-Human Transmission:** Once introduced, it spreads via direct contact (through broken skin or mucous membranes of the eyes, nose, or mouth) with:
    *   Blood, secretions, or organs of infected people.
    *   Infected surfaces and materials (e.g., bedding, clothing, and contaminated syringes).
*   **Special Risk Groups:** Health-care workers and close family members of infected individuals are at the greatest risk of contracting the infection.
*   **Persistence:** The virus can persist in semen for up to 3 months, although sexual transmission has not been definitively established.

### Pathogenesis and Clinical Features
The virus causes African hemorrhagic fever (also known as Ebola virus disease), a severe and highly fatal condition.

*   **Incubation Period:** Ranges from 2 to 12 days, with an average of 8 to 10 days.
*   **Initial Symptoms:** The onset is characterized by fever, headache, and severe muscle pain.
*   **Severe Disease:** Progresses rapidly to a severe hemorrhagic fever, marked by widespread bleeding into the skin, mucous membranes, gastrointestinal tract, and visceral organs. 
*   **Prognosis:** The mortality rate is exceedingly high, often surpassing 50%. Death is typically attributed to severe visceral organ necrosis and profound [[shock]].

### Laboratory Diagnosis

Because of the extreme virulence and high risk of laboratory-acquired infection, suspected samples must be handled with extreme caution in a Biosafety level 4 (BSL-4) facility. 

| Diagnostic Method | Target/Finding |
| :--- | :--- |
| **Microscopy** | Electron microscopy reveals the characteristic long, filamentous viruses. |
| **Molecular Methods** | [[Dengue\|RT-PCR]] and real-time RT-PCR assays are used for the rapid, accurate detection of viral RNA. |
| **Immunodiagnosis** | [[Enzyme-Linked Immunosorbent Assay\|ELISA]] is used for the demonstration of antiviral antibodies. |
| **Culture** | Virus isolation can be performed using the Vero cell line, but this is strictly limited to specialized reference laboratories due to biohazard risks. |

### Treatment and Prevention

*   **Treatment:** Currently, there is no specific [[Influenza#Antiviral Therapy|antiviral therapy]] available. Management relies entirely on supportive care, including rigorous rehydration and symptomatic treatment to improve survival odds.
*   **Prevention:** The cornerstone of prevention is the strict implementation of barrier techniques (such as robust personal protective equipment) when caring for infected individuals or handling clinical specimens. 
*   **Bioterrorism:** Due to its high mortality rate and the severe risk it poses, Ebola virus is classified as a Category A agent of bioterrorism.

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
