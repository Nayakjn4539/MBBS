---
status: pending
tags: []
subject: Dermatology
topic: Systemic Endemic Mycoses
up: 138
---

# Coccidioidomycosis

**Synonyms**: Coccidioidal granuloma, Valley fever, San Joaquin Valley fever.

#### Pathogenesis and Epidemiology
*   **Etiology**: Caused by the dimorphic fungus *Coccidioides*. 
*   **Transmission**: The majority of deep cutaneous fungal infections result from the inhalation of aerosolized fungus, establishing a primary pulmonary focus. 
*   **Risk Factors**: While it can affect healthy individuals, it is much more common and severe in immunocompromised patients, including those with [[AIDS]], organ transplants, congenital immunodeficiencies, and those taking [[Topical and Systemic Corticosteroids|corticosteroids]] or immunosuppressive agents.

#### Clinical Features
**1. Primary Pulmonary Coccidioidomycosis**
*   The initial infection typically presents as a pulmonary disease following inhalation of the fungal spores.

**2. Primary Cutaneous Coccidioidomycosis**
*   This is a very rare presentation. Skin disease should generally be considered a sign of systemic dissemination unless there is a clear history of direct inoculation or a colonized splinter is found embedded in the lesion.
*   **Morphology & Evolution**: Develops 1 to 3 weeks following inoculation as an indurated nodule that may eventually ulcerate. 
*   **Lymphatic Spread**: Over time, secondary nodules begin to appear along the distribution of the regional lymphatic vessels.
*   **Prognosis**: Lesions may undergo spontaneous recovery after several weeks, though patients are almost always treated with systemic antifungal agents.

**3. Disseminated Coccidioidomycosis**
*   Widespread systemic infection that occasionally involves the skin via hematogenous spread from the primary pulmonary focus.

**4. Coccidioidomycotic Meningitis**
*   A severe manifestation of disseminated disease involving the central nervous system that requires aggressive and prolonged therapy.

#### Laboratory Diagnosis
> [!warning] Diagram Alert
> Microscopic appearance of Coccidioides showing filaments of barrel-shaped arthrospores and spherical bodies

*   **Culture Warnings**: *Coccidioides* is highly infectious. Culture of these deep fungi should **never** be attempted in an office setting; they must be handled strictly in laboratories equipped with biocontainment hoods.
*   **Macroscopic Culture Features**: Grows readily at room temperature on Sabouraud dextrose agar within 2 to 7 days. Early colonies appear as small, slightly raised disks penetrating the medium. Older cultures turn brownish and become covered in a dusty layer of aerial hyphae.
*   **Microscopic Features**: Demonstrates spherical bodies throwing out filaments of barrel-shaped arthrospores. 
*   **Molecular Testing**: PCR primers and a DNA hybridization probe test targeting organism-specific ribosomal RNA are available for rapid and safe culture confirmation.

#### Treatment and Management
Management requires prolonged systemic antifungal therapy.

**Progressive Nonmeningeal Disease**
*   **First-line agents**: [[Fluconazole]] (400–800 mg/day) OR [[itraconazole]] (200 mg three times daily).
*   **Duration**: Treatment must be continued for 12 to 18 months, and many patients will require ongoing suppressive therapy.
*   **HIV/Immunocompromised**: Patients require lifelong suppressive doses (200 mg/day) along with potent antiretroviral therapy to improve overall outcomes.

**Coccidioidomycotic Meningitis**
*   **Regimen**: Fluconazole (400–1000 mg/day) OR itraconazole combined with intrathecal [[amphotericin B]]. Azole therapy in this setting is continued indefinitely. 
*   Liposomal amphotericin has also shown efficacy in animal models without the need for intrathecal administration.

**Refractory/Resistant Disease**
*   Azole resistance has been reported and must be suspected in patients exhibiting refractory disease. 
*   **Second-line options**: Newer agents with activity against *Coccidioides* include [[voriconazole]] (which has been successfully used in meningeal disease), [[caspofungin]], and [[posaconazole]].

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
