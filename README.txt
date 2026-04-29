This is a (very) early proof of concept for a yet to be named gardening game (project yard serves as a placeholder name). It's a crude build with plenty of bugs and clumsy design, and no tutorialisation or streamlining. Don't expect balanced design or riveting gameplay.

INTERACTION
The game has a few forms of interface, but only ever relies on the keyboard and either has you typing or using the arrow-keys.

      1. Input:
	The game will sometimes ask for an input, usually a name, which you provide
	by typing it and pressing 'enter'

      2. Menus:
	The game features navigable menus you can scroll through using the up
	and down arrow keys: '↓' and '↑'. Menus typically include a little flower
	that shows which option you're currently at.

      3. Cycling:
	The watering option uses arrow keys: '↓' and '↑' to cycle the value, and
	'enter' to select one and proceed, simmilar to menus.

      4. Continnuing:
	If you are ever in doubt, all interactable parts of the game conclude using
	a press of 'enter' so if it's unclear how to proceed, trying that will	
	hopefully do something.

    Notes on interaction:
     • If you for some unimaginable reason don't have arrow-keys on your keyboard
       or don't like using them, the way the cycling was coded allows the use of the
      'P' and 'H' keys for up and down, but you need to be pressing 'shift' or maybe
       caps lock works.

GAME INFO
You play as an aspiring gardener, and in this demo you have a single por with
four sections for plants, but anything you plant will share the same soil. The
specific pot you're using is called a QUADPOT(tm).

HOW TO PLAY
Your goal is to keep your plant(s) alive, and nurture them untill they grow by ensuring they have enough water, without drowing them. You manage moisture by adding water to the soil, and progress things by using the 'pass the time' option, you advance a number of days and see how your plant develops.

	Changelog
ver.2.0.1:
	Added Features:
	- changelog added to README.txt
	- plants can now be removed
	- added model for empty plant slots, now that it's possible to have no plants
	Bugfixes:
	- made drowning works as intended, plants now can't heal and take damage while
	  drowning
	- fixed crashbug when trying to replace a plant
	- fixed menubug for most terminals, keep in mind the program expects to have at
	  least 90 characters of width to display correctly.
	- menus are now propperly removed when selecting an options
	Quality of life improvements:
	- menu less jumpy, and offset from edge of screen
	- all options that change a state now have a visible confirmation before sending
	  you back to the menu
	- menu items renamed to make their function clearer
	- cultivation options now have capitalized headlines so it's easy to keep track
	  of where you are

If you have any bugreports or feedback you can contact me on wixbetwixed@gmail.com. This is currently a solo-project, and I'm still learning coding, so keep in mind that some limitations are reflections of this, and may not be fixable at this stage. Hopefully there will be plenty of improvements in the future.