$(document).ready(function () {
  $('#gridSize').change(function(event){
    const grid = $('#grid');
    const gridSize = parseInt($('#gridSize').val());
    grid.empty();
    for (let row = 0; row < gridSize; row++) {
      grid.append('<tr></tr>');
      for (let column = 0; column < gridSize; column++) {
        $('#grid tr:last').append("<td class='gridSquare'></td>")
      }
    }
  });
});