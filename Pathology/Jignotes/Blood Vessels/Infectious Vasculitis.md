---
status: pending
tags: []
subject: Pathology
topic: Blood Vessels
up: 376
---

# Infectious Vasculitis

### Definition and Overview
Infectious vasculitis is the inflammation of the blood vessel wall resulting from direct invasion and damage by a microbial pathogen. While the vast majority of [[vasculitis]] cases have an immunologic or autoimmune basis (such as immune complex deposition), infectious etiologies are less common but highly significant due to their potential to cause rapid vascular compromise, aneurysm formation, and systemic dissemination.

### Etiopathogenesis
The vascular involvement in infectious vasculitis generally arises through one of two primary routes:
1.  **Direct Local Extension:** Invasion of the blood vessel wall from an adjacent, surrounding area of active tissue infection. 
2.  **Hematogenous Spread:** Seeding of microorganisms during [[Sepsis|septicemia]] or via a septic embolus. For instance, infected friable vegetations from [[infective endocarditis]] can dislodge and travel through the bloodstream, eventually implanting in a distal vessel wall. 

### Causative Organisms
A wide variety of pathogens can directly infect the vasculature. 

**Mnemonic:** *To remember the pathogen categories causing infectious vasculitis, use:* 
**V**ery **F**ast **B**acteria **R**uin **S**pirochetes 
*(**V**iruses, **F**ungi, **B**acteria, **R**ickettsiae, **S**pirochetes)*

| Category | Specific Pathogens | Associated Pathological Features |
| :--- | :--- | :--- |
| **Bacteria** | Neisseria, Streptococcus species, Staphylococcus species, [[Mycobacterium tuberculosis]], [[Mycobacterium leprae]] | Capable of causing severe purulent inflammation and direct proteolytic destruction of the blood vessel wall. |
| **Fungi** | [[Aspergillus]], [[Mucormycosis\|Mucor]] | These are strictly angioinvasive fungi. They invade arterial walls, induce intense [[thrombosis]], and lead to downstream [[infarction]] (e.g., causing cerebral infarctions in rhinocerebral mucormycosis). |
| **Rickettsiae** | Causative agent of [[Rocky Mountain spotted fever]] | Organisms proliferate directly within the cytoplasm of endothelial cells, leading to acute necrosis, fibrin extravasation, and thrombosis of small blood vessels and arterioles. |
| **Spirochetes** | [[Treponema pallidum]] | Classically causes obliterative endarteritis (such as Heubner arteritis in the CNS), characterized by concentric intimal thickening and perivascular inflammation rich in plasma cells. |
| **Viruses** | Herpes zoster virus, Varicella virus | Cause a direct cytopathic effect on the [[Mechanisms maintining Fluidity of Blood\|endothelial cells]], leading to localized vascular inflammation. |

### Clinicopathological Complications
The direct microbial invasion of blood vessels carries several severe, life-threatening complications:

*   **Mycotic Aneurysm**: The inflammatory destruction and weakening of the arterial wall by a microbial infection can lead to an abnormal, focal, balloon-like dilation known as a mycotic aneurysm. These are highly prone to catastrophic rupture. Emboli originating from the left side of the heart (as seen in bacterial endocarditis) commonly lodge in the systemic circulation, causing [[abscesses]], infarcts, and seeding these mycotic aneurysms in organs like the brain, spleen, and kidneys.
*   **Thrombosis and Ischemia**: The invasion of the vascular endothelium by organisms—particularly classic angioinvasive fungi like Mucor and Aspergillus—triggers the coagulation cascade. This results in localized luminal thrombosis and subsequent ischemic necrosis or infarction of the tissues supplied by the affected vessel. 
*   **Disseminated Intravascular Coagulation (DIC)**: Overwhelming systemic infections and fulminant bacteremia (e.g., severe septicemic plague or meningococcemia) can induce widespread endothelial injury. This activates diffuse intravascular coagulation, leading to systemic microthrombi formation and concurrent depletion of clotting factors.

> [!warning] Diagram Alert
> Flowchart showing the pathogenesis of infectious vasculitis initiated by septic emboli or direct invasion, progressing to endothelial damage, and culminating in complications like mycotic aneurysm, thrombosis, and downstream infarction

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
