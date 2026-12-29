package shape;

import states.PlayState;

/** Shape Engine: first vertical gameplay layout. */
class VerticalPlay
{
	public static function prefs():Void
	{
		ClientPrefs.data.downScroll = true;
		ClientPrefs.data.middleScroll = false;
		ClientPrefs.data.opponentStrums = false;
	}

	public static function layout(game:PlayState):Void
	{
		var lane:Float = FlxG.width / 4;
		for (i in 0...game.playerStrums.length)
		{
			var strum = game.playerStrums.members[i];
			strum.x = lane * (i + 0.5) - strum.width / 2;
			strum.y = FlxG.height - 260;
			strum.downScroll = true;
		}
		for (strum in game.opponentStrums.members)
			strum.visible = false;
	}
}
