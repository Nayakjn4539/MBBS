---
status: pending
tags: []
subject: Physiology
topic: Pregnancy
up: 1060
---

# Fertilization

### OVERVIEW OF FERTILIZATION

Fertilization is the sequence of events by which a mature oocyte (ovum) and a spermatozoon (sperm) fuse to form a single diploid cell, the zygote. 

**Timing and Viability**
*   **Sperm Viability:** Following ejaculation into the [[vagina]], sperms remain capable of fertilizing an egg typically for 24 to 48 hours (though they may survive up to 3 to 5 days in the female genital tract).
*   **Ovum Viability:** The fertilizable life of an ovulated egg is only about 24 hours.
*   **Fertile Window:** For conception to occur, coitus should ideally take place in the period of two days before and one day after ovulation (e.g., days 12, 13, 14, and 15 of a standard 28-day [[menstrual cycle]]).

---

### STEPS OF FERTILIZATION

> [!warning] Diagram Alert
> Sequential events in fertilization including capacitation, acrosomal reaction, and fusion of sperm and ovum

#### 1. Capacitation
Before a sperm can fertilize an ovum, it must undergo a final maturation process within the female genital tract known as capacitation.
*   **Washing away of inhibitors:** The fluids of the [[uterus]] and fallopian tube wash away inhibitory factors present in the [[seminal fluid]] that suppress sperm activity.
*   **Loss of Cholesterol:** While in the male genital ducts, the sperm acrosome is covered by [[cholesterol]], which prevents enzyme release. As the sperm swims upward into the uterine cavity, it loses this cholesterol, making the head of the sperm much weaker and ready for enzyme release.
*   **Calcium Influx:** A [[Adenylyl Cyclase-cAMP System|cAMP]]-mediated Calcium influx into the sperm membrane occurs, which drastically increases sperm motility (a hyperactivated state). 
*   **Acrosome Priming:** This [[Calcium]] influx also primes the acrosome to rapidly release its enzymes when it reaches the ovum.

#### 2. The Acrosomal Reaction
Once the capacitated sperm reaches the fallopian tube, it encounters the ovum, which is surrounded by multiple layers of [[granulosa cells]] (the corona radiata) and a thick glycoprotein shell called the zona pellucida.
*   **Enzyme Release:** The acrosome releases powerful lytic enzymes locally.
*   **Hyaluronidase Action:** Hyaluronidase depolymerizes the hyaluronic acid that holds the granulosa cells together, allowing the sperm to clear a path.
*   **Proteolytic Action:** Proteolytic enzymes further digest the surrounding tissue cells of the ovum.

#### 3. Penetration and Fusion
*   **Receptor Binding:** Within minutes, the sperm head binds to specific receptor proteins on the zona pellucida.
*   **Penetration:** The sperm penetrates the zona pellucida and enters the perivitelline space.
*   **Membrane Fusion:** The sperm and the ovum cell membrane fuse. Current evidence demonstrates that the *side* of the sperm head, rather than the tip, fuses with the egg cell membrane. Within 30 minutes, the sperm head and the oocyte fuse completely to form a single cell.

#### 4. Prevention of Polyspermy
Normally, only one sperm fertilizes the ovum. 
*   **Zona Pellucida Hardening:** Immediately after the first sperm fuses, a process known as the cortical reaction takes place. This leads to the hardening of the zona pellucida, which serves as a [[polyspermy block]], preventing any additional sperm from entering.
*   **Sperm Disintegration:** The remaining un-fused sperms disintegrate and liquefy within the female genital tract.

#### 5. Formation of the Zygote
*   Upon successful fusion, the male pronucleus (from the sperm) and the female pronucleus (from the ovum) merge. 
*   This restores the diploid number of chromosomes and marks the official formation of the zygote.

---

### APPLIED PHYSIOLOGY: IN VITRO FERTILIZATION (IVF)

In clinical settings for infertility, In Vitro Fertilization mimics these natural steps outside the body.
*   **Sperm Preparation:** Sperm is prepared using wash and swim-up or density gradient centrifugation techniques to simulate natural capacitation.
*   **Insemination:** Approximately 50,000 to 100,000 capacitated sperm are placed in a culture medium with the oocyte within 4–6 hours of egg retrieval.
*   **Confirmation:** Successful fertilization is verified 16–18 hours post-insemination by identifying the presence of two pronuclei.

> **Mnemonic:** To remember the sequence of fertilization events: **C**ats **A**lways **P**ounce **F**or **Z**ebras
> *   **C**apacitation
> *   **A**crosomal reaction
> *   **P**enetration
> *   **F**usion
> *   **Z**ygote formation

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
