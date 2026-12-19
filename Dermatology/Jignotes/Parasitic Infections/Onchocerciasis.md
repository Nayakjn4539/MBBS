---
status: pending
tags: []
subject: Dermatology
topic: Parasitic Infections
up: 98
---

# Onchocerciasis

**Etiology and Epidemiology**
*   **Pathogen**: Caused by the nematode parasite [[Onchocerca volvulus]]. 
*   **Vector**: Spread by the bite of the Simulium damnosum (blackfly), which typically breeds around rivers.
*   **Geography**: Predominantly found in equatorial West Africa.

> [!warning] Diagram Alert
> Life cycle of Onchocerca volvulus showing transmission to humans via the blackfly vector

**Pathogenesis and Life Cycle**
*   The blackfly injects larval forms, known as [[Brugia Malayi#Microfilariae|microfilariae]], into the skin during a bite.
*   Over a period of years, these larvae develop into adult onchocercal worms.
*   The adult worms are extremely long (up to 1 meter) and thin (1–2 mm in diameter) and live curled up within the subcutis.
*   They become encased in a palpable, host-supplied fibrous capsule forming subcutaneous nodules.
*   The adult female worms produce enormous numbers of microfilariae, which subsequently invade the subcutaneous tissue of large areas of the skin, particularly on the trunk.
*   The adult worms contain an intracellular symbiotic bacteria known as Wolbachia, which is essential for their reproduction and survival.

**Clinical Features**
*   **Cutaneous Manifestations**: 
    *   Subcutaneous nodules (onchocercomas) where the adult worms reside.
    *   Invasion of the skin by microfilariae leads to severe pruritus and dermatitis.
*   **Ocular Manifestations**: 
    *   Migration of microfilariae into the eye can lead to ocular damage, contributing to high ocular microfilarial counts that require suppression to prevent progressive disease.

**Diagnosis**
*   **Laboratory Tests**: Specific serologic tests and PCR-based diagnostic tests utilizing blood and skin biopsies are available and effective for detecting filarial parasites.
*   **Mazzotti test reaction**: Administration of a single oral dose of 50 mg of [[diethylcarbamazine]] provokes a hypersensitivity reaction characterized by [[edema]], itching, [[fever]], arthralgias, and a severe exacerbation of pruritus. A positive reaction strongly supports the clinical diagnosis of onchocerciasis.

**Treatment and Management**

*   **Medical Therapy**:
    *   **Drug of Choice**: [[Ivermectin]] administered as a single oral dose of 150 µg/kg.
    *   **Maintenance**: Skin microfilaria counts remain low for about 6 months post-treatment; therefore, ivermectin should be repeated every 6 months to safely suppress both dermal and ocular microfilarial counts. More frequent dosing does not appear to provide additional benefit in reducing counts.
    *   **Adjunct Therapy**: [[Doxycycline]] is used to target the symbiotic bacteria Wolbachia. Killing these bacteria leads to the long-term sterility of adult female worms. 
*   **Surgical Therapy**: 
    *   Onchocercomas (the nodules containing the adult worms) may be surgically excised whenever feasible.
*   **Cautions in Endemic Areas**: 
    *   In regions where both onchocerciasis and loiasis are endemic, treating a patient who has a high [[Loa loa]] load with ivermectin carries a greater risk of serious side effects. Proper monitoring and supportive treatment must be available if ivermectin is utilized in these co-infected patients.

**Mnemonic to remember Onchocerciasis features: BLACKFLY**
*   **B** - Blackfly vector (Simulium damnosum)
*   **L** - Loa loa co-infection caution with ivermectin
*   **A** - Adult onchocercal worms live in nodules
*   **C** - Cutaneous biopsies for PCR diagnosis
*   **K** - Kills Wolbachia with Doxycycline
*   **F** - Fibrous capsule surrounding worms
*   **L** - Long-term Ivermectin therapy (repeated every 6 months)
*   **Y** - Year-long incubation (takes years to fully develop into adult worms)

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
