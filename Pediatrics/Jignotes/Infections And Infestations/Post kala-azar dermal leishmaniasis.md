---
status: pending
tags: []
subject: Pediatrics
topic: Infections And Infestations
up: 236
---

# Post kala-azar dermal leishmaniasis

The provided sources contain comprehensive information on **Kala-azar (Visceral Leishmaniasis)**, but they do not explicitly mention or describe **Post kala-azar dermal leishmaniasis (PKDL)**. I have provided the relevant details on Kala-azar drawn directly from the sources below, followed by an explanation of PKDL using outside medical knowledge (which you may want to independently verify).

### Kala-azar (Visceral Leishmaniasis) [From the Sources]

**Etiology and Epidemiology**
Kala-azar is a parasitic infection caused by the protozoan *Leishmania donovani*. It is transmitted from human to human by the bite of the *Phlebotomus argentipes* sandfly. In regions like India (where 90% of the cases occur in Bihar, alongside West Bengal, Jharkhand, and UP), humans serve as the sole reservoir for the disease. The highest peak of infection occurs in children aged 5 to 9 years.

**Pathogenesis**
Once inoculated into the host during a sandfly blood meal, the *promastigote* forms of the parasite enter host macrophages. Inside the macrophages, they transform into *amastigote* forms (often referred to as Leishmania donovani or LD bodies), multiply rapidly, and rupture the cells to infect additional macrophages.

**Clinical Features**
The disease typically presents with a chronic onset characterized by:
*   High-grade fever, emaciation, and marked pallor.
*   Huge, firm, and non-tender splenomegaly (which classically becomes prominent around 6 months after the onset) and hepatomegaly.
*   Darkening of the skin, a feature that originally gave the disease the name "Kala-azar" (black fever).
*   Pancytopenia, which can lead to bleeding diatheses such as epistaxis and petechiae.

**Diagnosis**
*   **Parasitological:** The gold standard is the demonstration of intracellular LD bodies (amastigotes) via bone marrow aspiration, splenic puncture (which carries a risk of hemorrhage), or thick peripheral blood smears.
*   **Serological:** The rK39 antigen dipstick is the best rapid diagnostic tool for remote areas, offering results in 20 minutes with 93% sensitivity and 95% specificity. Other tests include ELISA and Immunofluorescence assays (IFAT).
*   **Indirect Evidence:** Complete blood counts showing anemia, leukopenia, thrombocytopenia, and an inverted leukocyte to erythrocyte ratio.

**Treatment**
*   **Amphotericin B:** Lipid formulation Amphotericin B is currently the drug of choice. Though it can be nephrotoxic and costly, it requires a shorter hospital stay. 
*   **Miltefosine:** A newer oral drug given for 28 days. 
*   **Paromomycin:** Considered a safe, efficient, and promising treatment.
*   **Sodium stibogluconate (SSG):** A pentavalent antimony compound that was the historical first-line treatment for decades but is no longer preferred due to increasing resistance.

***

### Post Kala-azar Dermal Leishmaniasis (PKDL) [Information from Outside Sources]
*Please note that the following information regarding PKDL is not from the provided sources and should be independently verified.*

**Definition**
Post kala-azar dermal leishmaniasis (PKDL) is a recognized late complication/sequela of Visceral Leishmaniasis. It characteristically develops months to years after a patient has been successfully treated and apparently cured of Kala-azar.

**Clinical Features**
PKDL manifests as a progressive spectrum of skin lesions without systemic or visceral involvement. It generally begins as hypopigmented macules and progresses into erythematous papules and fleshy nodules. The rash typically first appears on the face (especially in the perioral region) and can later disseminate to the trunk and extremities.

**Epidemiological Significance**
PKDL is of immense public health importance. Because the nodular skin lesions are heavily laden with *Leishmania donovani* amastigotes, patients with PKDL serve as the primary human reservoir for the parasite during inter-epidemic periods. They are largely responsible for maintaining the transmission cycle of Kala-azar in the community.

**Diagnosis and Treatment**
Diagnosis is typically made by demonstrating the parasite in skin slit smears or biopsies from the nodules. PKDL is notoriously difficult to treat compared to primary Visceral Leishmaniasis, requiring significantly longer therapeutic regimens (e.g., prolonged courses of Miltefosine or multiple, extended cycles of Amphotericin B).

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
