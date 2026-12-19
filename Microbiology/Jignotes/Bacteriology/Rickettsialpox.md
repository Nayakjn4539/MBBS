---
status: pending
tags: []
subject: Microbiology
topic: Bacteriology
up: 143.2
Date: 2026-03-17
Time: 08:51
video link:
---
Rickettsialpox is a communicable zoonotic disease that belongs to the spotted fever group of rickettsial infections. The causative infectious agent of the disease is the bacterium *Rickettsia akari*. 

**Transmission and Vectors**
The disease is transmitted to humans through the bite of infected mites, specifically identified as the trombiculid mite. These arthropods serve as vectors, acquiring the *Rickettsia akari* bacteria from infected animals and subsequently inoculating humans during a bite. 

**Reservoirs of Infection**
The primary mammalian reservoir for Rickettsialpox is the mouse, most notably the common house mouse (*Mus musculus*). However, the role of the mite extends beyond simply being a vector; the mite also acts as a true reservoir for the disease. This dual role is possible because *Rickettsia akari* undergoes transovarial transmission within the mite. Transovarial transmission allows an infected female mite to pass the rickettsial bacteria directly to her eggs and offspring, effectively maintaining the infection within the mite population across successive generations without strictly needing to acquire it from a mammalian host again.

**Clinical Presentation and Management**
Clinically, Rickettsialpox can be challenging to visually diagnose because its presentation mimics other vesicular viral diseases. Most notably, the disease produces lesions that may be easily confused with atypical cases of chickenpox. While Rickettsialpox is a distinct entity, rickettsial infections in general are typically treated using broad-spectrum antibiotics, with tetracycline being the standard drug of choice for combating these intracellular bacterial pathogens.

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
