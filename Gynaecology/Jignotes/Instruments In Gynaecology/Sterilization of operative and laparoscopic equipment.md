---
status: pending
tags: []
subject: Gynaecology
topic: Instruments In Gynaecology
up: 356
---

### Sterilization of Operative and Laparoscopic Equipment

Effective sterilization is paramount in gynaecological surgery to prevent surgical site infections. The method chosen depends largely on the material of the instrument (stainless steel, plastic, fiberoptic) and its intended use (critical, semi-critical).

#### 1. General Operative Instruments
Most general surgical instruments used in gynaecology are made of **stainless steel**. The standard methods for sterilizing these items are **autoclaving** (steam under pressure) and **boiling** (high-level disinfection).

**Key Instruments and Sterilization Methods**

| Instrument Category | Examples | Material | Preferred Sterilization |
| :--- | :--- | :--- | :--- |
| **Speculums** | Sims' speculum<br>Cusco's speculum<br>Auvard's speculum<br>Fergusson’s tubular speculum | Stainless Steel | **Autoclaving** or **Boiling** |
| **Retractors** | Sims' anterior vaginal wall retractor<br>Doyen's retractor | Stainless Steel | **Autoclaving** (preferred for Doyen's) |
| **Forceps & Clamps** | Sponge holding forceps<br>Kocher's clamp,<br>Allis tissue forceps<br>Vulsellum<br>Tenaculum | Stainless Steel | **Autoclaving** or **Boiling** |
| **Dilators & Curettes** | Hegar's dilator<br>Sharp and blunt curette<br>Flushing curette<br>Cuzzi placental curette | Stainless Steel | **Autoclaving** or **Boiling** |
| **Miscellaneous** | Uterine sound<br>Bladder sound<br>Kidney tray<br>IUCD removing hook | Stainless Steel | **Autoclaving** or **Boiling** |

**Notes on Specific Items:**
*   **Karman Cannula:** Used for suction evacuation. Available in metal or plastic. Plastic cannulas are preferred as they are less traumatic, transparent, and disposable. Metal ones can be autoclaved; plastic ones are typically sterilized via gas (ETO) or high-level chemical disinfection if reused, though single-use is standard.
*   **Leech Wilkinson Cannula:** Used for [[hysterosalpingography]] (HSG) and chromopertubation. Made of stainless steel; sterilized by autoclaving or boiling.

#### 2. Laparoscopic Equipment Sterilization
Laparoscopic surgery involves a mix of robust metal instruments and delicate optical/electronic devices.

**A. Optical Systems (Laparoscopes/Telescopes)**
*   **Structure:** Contain delicate **fiberoptic bundles** for light transmission and a series of **rod lenses** for image transmission.
*   **Sterilization:** High heat (autoclaving) can damage the seals and optics of older or non-autoclavable scopes.
    *   **Preferred:** **Gas Sterilization** (Ethylene Oxide - ETO), **Plasma Sterilization** (Hydrogen Peroxide Gas Plasma), or **Chemical Sterilization** (soaking in 2% Glutaraldehyde/Cidex for 10+ hours for sterilization, 20 minutes for high-level disinfection).
    *   **Modern Autoclavable Scopes:** Some newer telescopes are designed to withstand autoclaving (flash cycles), but manufacturer instructions must be strictly followed.

**B. Light Cables**
*   **Fiberoptic cables:** Transmit light from a cold light source. They are fragile and can break if bent sharply.
*   **Sterilization:** Gas sterilization or high-level disinfection.

**C. Metal Hand Instruments**
*   **Types:** Nondisposable forceps, scissors, graspers, needle holders.
*   **Insulation:** Many have electrical insulation for electrosurgery (monopolar/bipolar). Integrity of insulation must be checked to prevent thermal injury.
*   **Sterilization:** Can usually be disassembled and **autoclaved**. Ensure complex jaws are open/disassembled for steam penetration.

**D. Trocar and Cannula Systems**
*   **Disposable:** Typically come pre-sterilized (gamma irradiation or ETO) in packs. Designed for single use.
*   **Reusable:** Metal trocars and cannulas are stainless steel and can be **autoclaved**. They have trumpet valves or trap doors that must be cleaned of bioburden before sterilization.

**E. Insufflation Needles**
*   **[[Instruments used in Laparoscopic Surgery#Veress Needle|Veress needle]]:** Contains a spring-loaded blunt stylet.
*   **Sterilization:** Reusable metal Veress needles are **autoclaved**. Disposable versions are pre-sterilized.

#### 3. Summary of Sterilization Methods

| Method | Agent | Suitable For |
| :--- | :--- | :--- |
| **Autoclaving** (Steam) | Moist heat under pressure ($121^\circ$C or $134^\circ$C) | Most **stainless steel** operative instruments (forceps, speculums, metal trocars). |
| **Boiling** | Moist heat ($100^\circ$C) | Metal instruments (less effective than autoclaving for spores; considered high-level disinfection). Common for items like kidney trays and simple forceps. |
| **Chemical** (Cold) | **Glutaraldehyde** (Cidex), Orthophthaldehyde | Heat-sensitive items: **Laparoscopes**, fiberoptic cables, plastic items. Requires soaking. |
| **Gas** | **Ethylene Oxide (ETO)** | Heat/moisture-sensitive items: Cameras, electrical cords, delicate plastics. Long cycle time. |
| **Plasma** | Hydrogen Peroxide Gas Plasma | Heat/moisture-sensitive items. Faster than ETO. Good for scopes. |

> [!warning] Diagram Alert
> Image of an autoclave machine and a tray of stainless steel instruments (speculums, forceps) ready for sterilization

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
